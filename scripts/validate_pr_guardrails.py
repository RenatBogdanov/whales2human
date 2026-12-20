#!/usr/bin/env python3
"""Fast, advisory PR/methodology checks for whales2human (Python stdlib only)."""
from __future__ import annotations

import argparse
import dataclasses
import os
import re
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath
from typing import Iterable, Mapping


@dataclasses.dataclass(frozen=True, order=True)
class Finding:
    path: str
    line: int
    rule: str
    message: str
    fix: str


RECORD_FILES = {"LOG.md", "DISCOVERY_REVIEWS.md", "SOURCES.md"}
BLOCKED_BASENAMES = {"sperm-whale-dialogues.csv", "haifa_annotations.csv"}
IGNORED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules"}


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, max(0, offset)) + 1


def check_segmentwhale(path: str, text: str, out: list[Finding]) -> None:
    safe = (
        "not evidence", "not proof", "not a caller", "not caller identity",
        "not an identity", "does not identify", "do not identify",
        "cannot identify", "can't identify", "cannot establish",
        "does not establish", "cannot independently establish", "do not establish",
        "not evidence that", "labels are not caller identities",
        "overlap index", "annotation label", "local annotation",
        "not biological identity", "not caller continuity",
    )
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if "SegmentWhale" not in line:
            continue
        context = " ".join(lines[max(0, i - 2):min(len(lines), i + 3)]).lower()
        if any(phrase in context for phrase in safe):
            continue
        if re.search(r"\b(caller|identity|individual whale|same whale|speaker identity|recipient identity)\b", context):
            out.append(Finding(
                path, i + 1, "M01",
                "S05 SegmentWhale is discussed as caller/individual identity without an explicit qualification.",
                "Describe it as an annotation/overlap label; cite the #159 timing-and-row-order reconstruction and do not infer caller continuity.",
            ))


def check_intervals(path: str, text: str, out: list[Finding]) -> None:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not re.search(r"\bafter\s*<\s*(?:w|window|threshold)\b", line, re.I):
            continue
        context = " ".join(lines[max(0, i - 1):min(len(lines), i + 2)])
        if re.search(r"(?:0\s*<=\s*after|after\s*>=\s*0|after\s*>\s*-1)", context, re.I):
            continue
        out.append(Finding(
            path, i + 1, "M02",
            "An interval upper-bound test may count negative overlaps as post-ending resumptions.",
            "Use 0 <= after < window; report negative overlaps separately and retain rows with no successor as right-censored.",
        ))
    if re.search(
        r"right.?censor(?:ed|ing)?.{0,100}(?:count|treat|include).{0,30}positive|"
        r"(?:count|treat|include).{0,30}positive.{0,100}right.?censor",
        text, re.I | re.S,
    ):
        out.append(Finding(
            path, 1, "M02",
            "Right-censored observations may be counted as positive follow-up intervals.",
            "A missing successor is censored, not a positive interval; keep censored, negative/overlapping and positive intervals separate.",
        ))
    if re.search(
        r"if\s+(?:next_start|successor|next_row)\s+is\s+None\s*:[\s\S]{0,100}"
        r"(?:positive_intervals|positive_count)\s*\+?=",
        text, re.I,
    ):
        out.append(Finding(
            path, 1, "M02",
            "A missing successor appears to increment a positive-interval count.",
            "Count rows with no successor as right-censored; do not add them to positive intervals.",
        ))


def function_block(lines: list[str], start: int) -> str:
    block = [lines[start]]
    for line in lines[start + 1:]:
        if re.match(r"^\s*(?:async\s+)?def\s+\w+", line):
            break
        block.append(line)
    return "\n".join(block)


def check_shape_dedup(path: str, text: str, out: list[Finding]) -> None:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not re.search(
            r"\bdef\s+\w*(?:dedup|same_coda|one_view_per_coda)\w*\s*\(",
            line, re.I,
        ):
            continue
        block = function_block(lines, i)
        shape_match = re.search(
            r"(shape|similar|signature|gap.sequence|ici|"
            r"gaps?\s*(?:within|<=|<|difference)|"
            r"(?:within|<=|<).{0,35}gaps?|\.gaps\b|\bgaps\b)",
            block, re.I,
        )
        # A same-event deduplicator must compare absolute positions as well as
        # interval shape. Merely grouping by date/tag/count is not an event key.
        absolute_match = re.search(
            r"(absolute.?time|event.?time|timestamp|time.?overlap|"
            r"intersect|start_time|end_time|\.times\b|\bTsTo\b|"
            r"onset.?time|click.?times)",
            block, re.I,
        )
        if shape_match and not absolute_match:
            out.append(Finding(
                path, i + 1, "M03",
                "Cross-tag/window deduplication uses similar gap/ICI shapes without checking absolute event time.",
                "Do not collapse records on gap similarity alone. Require a prespecified same-event key such as coincident absolute click times/overlap; report shape-only matches as sensitivity, not duplicates.",
            ))


def check_bootstrap(path: str, text: str, out: list[Finding]) -> None:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if not re.search(r"def\s+\w*bootstrap\w*\s*\(", line, re.I):
            continue
        block = function_block(lines, i)
        if not re.search(r"(ratio|coda|click|row)s?", block, re.I):
            continue
        if re.search(
            r"(cluster|encounter|recording.?date|segment).{0,50}(resampl|bootstrap)|"
            r"(resampl|bootstrap).{0,50}(cluster|encounter|recording.?date|segment)",
            block, re.I,
        ):
            continue
        if re.search(r"(random\.choice|random\.choices|rng\.choice|rng\.choices|\.sample\s*\(|shuffle\s*\()", block):
            out.append(Finding(
                path, i + 1, "M04",
                "Bootstrap appears to resample individual rows/codas rather than the declared independent cluster unit.",
                "Resample prespecified independent groups (for example date, encounter or segment), retaining all observations within each sampled group.",
            ))


def check_overlap_groups(path: str, text: str, out: list[Finding]) -> None:
    if not re.search(r"\bafter_hit\b", text) or not re.search(r"\bbase_after\b", text):
        return
    if re.search(r"base_after\s*=\s*(?:non_hit|not_hit|nonhit|disjoint|complement)", text, re.I):
        return
    if re.search(r"(review found|identified the overlap|was corrected|disjoint groups are now used)", text, re.I):
        return
    line = next((i + 1 for i, value in enumerate(text.splitlines()) if "base_after" in value), 1)
    out.append(Finding(
        path, line, "M05",
        "The after_hit subset and base_after comparison may overlap (for example, hit rows inside an all-transition denominator).",
        "Build mutually exclusive hit and non-hit predecessor groups; report each numerator and denominator separately.",
    ))


def check_count_drift(path: str, text: str, out: list[Finding]) -> None:
    expected = re.search(
        r"\bexpected\s*(?:count|rows?)?\s*(?:was|is|of)?\s*[:=]?\s*(\d+)\b", text, re.I
    )
    observed = re.search(
        r"\b(?:observed|actual|found)\s*(?:count|rows?)?\s*(?:was|is|of)?\s*[:=]?\s*(\d+)\b",
        text, re.I,
    )
    if not expected or not observed or expected.group(1) == observed.group(1):
        return
    if re.search(r"(discrepancy|unexplained|not reconciled|superseded|like.for.like correction)", text, re.I):
        return
    out.append(Finding(
        path, line_of(text, observed.start()), "M06",
        f"Observed count ({observed.group(1)}) differs from frozen expected count ({expected.group(1)}) without an explicit reconciliation note.",
        "Show the selection funnel, compare like-for-like units, preserve the frozen expectation and explain any remaining difference without inventing exclusions.",
    ))


def check_readme_no_change(files: Mapping[str, str], changed: set[str], added: Mapping[str, list[str]], out: list[Finding]) -> None:
    if "README.md" not in changed or "DISCOVERY_REVIEWS.md" not in changed:
        return
    review_additions = "\n".join(added.get("DISCOVERY_REVIEWS.md", []))
    if not re.search(r"No discovery changed", review_additions, re.I):
        return
    line = next((i + 1 for i, value in enumerate(files.get("README.md", "").splitlines()) if value.strip()), 1)
    out.append(Finding(
        "README.md", line, "P01",
        "README.md changed in a contribution whose new discovery-review entry says no discovery changed.",
        "Move the dated review note to DISCOVERY_REVIEWS.md and leave the README discovery table unchanged unless evidence changes a finding.",
    ))


def check_source_hashes(
    path: str,
    text: str,
    sources: str,
    out: list[Finding],
    line_numbers: list[int] | None = None,
    *,
    all_paths: Iterable[str] = (),
    verification_material: str = "",
) -> None:
    """Check external input names, ignoring generated outputs and verified aliases."""
    tracked_basenames = {PurePosixPath(value).name.lower() for value in all_paths}
    aliases = {
        "haifa_annotations.csv": ("haifa annotation csv",),
        "retag.csv": ("dswp-2014-2016-retagged-maor-2025.csv",),
        "s19.csv": ("dswp-2014-2016-retagged-maor-2025.csv",),
        "masking.csv": ("Supplement_data.csv", "MaskingIndicators"),
        "buzz.zip": ("Data Sheet 1", "Data_Sheet_1.ZIP"),
        "sheets.zip": ("Data Sheet 1", "Data_Sheet_1.ZIP"),
    }
    output_names = {"replay.csv", "transfer.csv", "cases.csv", "check.csv"}
    pattern = r"\b([A-Za-z0-9_.-]+\.(?:csv|xlsx|zip))\b"
    for match in re.finditer(pattern, text, re.I):
        filename = match.group(1)
        lower_name = filename.lower()
        offset_line = line_of(text, match.start())
        reported_line = line_numbers[offset_line - 1] if line_numbers and offset_line <= len(line_numbers) else offset_line
        line_start = text.rfind("\n", 0, match.start()) + 1
        line_end = text.find("\n", match.end())
        context_line = text[line_start:len(text) if line_end < 0 else line_end]

        if lower_name in tracked_basenames or lower_name in output_names:
            continue
        if re.search(r">\s*[\"']?[^\s\"']*" + re.escape(filename) + r"\b", context_line):
            continue

        occurrences = list(re.finditer(re.escape(filename), sources, re.I))
        alias_terms = aliases.get(lower_name, ())
        if not occurrences and alias_terms:
            for term in alias_terms:
                occurrences.extend(re.finditer(re.escape(term), sources, re.I))

        if not occurrences and lower_name == "s06-v2.zip":
            has_s06_manifest = (
                "S06" in sources
                and "S06/" in verification_material
                and len(re.findall(r"\b[0-9a-f]{64}\b", verification_material, re.I)) >= 8
                and re.search(r"(unzip|extract)", verification_material, re.I)
            )
            if has_s06_manifest:
                continue

        if not occurrences:
            out.append(Finding(
                path, reported_line, "P03",
                f"External data input {filename} is referenced but is not recorded in SOURCES.md.",
                "Add full source credit, stable link/version, terms, exact use and a SHA-256 verification note; do not bundle the raw file.",
            ))
            continue

        verified = False
        for occurrence in occurrences:
            section = sources[max(0, occurrence.start() - 500):min(len(sources), occurrence.end() + 2600)]
            if re.search(r"SHA-?256[\s\S]{0,120}\b[0-9a-f]{64}\b", section, re.I):
                verified = True
                break

        if not verified:
            source_hashes = set(re.findall(r"\b[0-9a-f]{64}\b", sources, re.I))
            material_hashes = set(re.findall(r"\b[0-9a-f]{64}\b", verification_material, re.I))
            nearby = text[max(0, match.start() - 1400):min(len(text), match.end() + 1400)]
            local_hashes = set(re.findall(r"\b[0-9a-f]{64}\b", nearby, re.I))
            verified = bool(local_hashes.intersection(source_hashes | material_hashes))

        if not verified:
            out.append(Finding(
                path, reported_line, "P03",
                f"SOURCES.md mentions {filename} but no nearby SHA-256 verification is recorded.",
                "Record the exact input checksum beside the source entry or verify the pinned extracted files against a source-ledger/input-manifest SHA-256; distinguish generated outputs from external inputs.",
            ))


def check_cli_replay(path: str, files: Mapping[str, str], out: list[Finding]) -> None:
    if not (path.startswith("experiments/") and path.endswith(".py")):
        return
    parts = PurePosixPath(path).parts
    name = PurePosixPath(path).name
    if "tests" in parts or name.startswith("test_") or name.endswith(("_test.py", "_check.py")):
        return

    script_text = files.get(path, "")
    if "__main__" not in script_text and "argparse.ArgumentParser" not in script_text and "argparse" not in script_text:
        return

    parent = PurePosixPath(path).parent.as_posix()
    module = PurePosixPath(path).with_suffix("").as_posix().replace("/", ".")
    candidates = []
    for doc_path, content in files.items():
        if not doc_path.endswith(".md"):
            continue
        if doc_path == "experiments/README.md" or PurePosixPath(doc_path).parent.as_posix() == parent:
            candidates.append(content)

    runner = re.compile(
        r"(?<!\w)(?:python(?:3(?:\.\d+)*)?|[A-Za-z0-9_./$-]*python(?:3(?:\.\d+)*)?|\$[A-Za-z_][A-Za-z_0-9]*)[\"']?\s+"
    )
    for doc in candidates:
        for line in doc.splitlines():
            has_path = path in line
            has_module = bool(re.search(r"-m\s+" + re.escape(module) + r"\b", line))
            if (has_path or has_module) and runner.search(line) and (re.search(r"-I(?:B)?\b", line) or has_module):
                return

    out.append(Finding(
        path, 1, "P04",
        "Changed experiment script has no exact Python replay command in its experiment README/plan.",
        f"Add a copyable command such as python -I {path} <external-input-path> to experiments/README.md or the adjacent plan/README, and state expected output and input version.",
    ))


def check_tables(path: str, text: str, out: list[Finding], added_line_numbers: Iterable[int] | None = None) -> None:
    lines = text.splitlines()
    added = set(added_line_numbers) if added_line_numbers is not None else set(range(1, len(lines) + 1))
    i = 0
    while i < len(lines):
        if not lines[i].lstrip().startswith("|"):
            i += 1
            continue
        block: list[tuple[int, str]] = []
        while i < len(lines) and lines[i].lstrip().startswith("|"):
            block.append((i + 1, lines[i]))
            i += 1
        expected = block[0][1].count("|")
        for line_no, row in block[1:]:
            if line_no not in added:
                continue
            pipes = row.count("|")
            if pipes != expected:
                out.append(Finding(
                    path, line_no, "P05",
                    f"Markdown table row has {pipes} pipe separators; this table header has {expected}.",
                    "Keep the same number of cells as the header. Move a misplaced contribution row into the correct table and preserve its content.",
                ))
        separator_line = block[1][0] if len(block) > 1 else None
        header_added = block[0][0] in added
        separator_added = separator_line in added if separator_line is not None else False
        if len(block) > 1 and (header_added or separator_added) and not re.fullmatch(
            r"\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*", block[1][1]
        ):
            out.append(Finding(
                path, block[0][0], "P05",
                "Markdown table header is not followed by a valid separator row.",
                "Add a separator row with one --- cell per header column.",
            ))


def check_links(path: str, text: str, additions: Iterable[str], root: Path, out: list[Finding]) -> None:
    remaining: dict[str, int] = {}
    for value in additions:
        remaining[value] = remaining.get(value, 0) + 1
    for line_no, line in enumerate(text.splitlines(), start=1):
        if remaining.get(line, 0) <= 0:
            continue
        remaining[line] -= 1
        for match in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", line):
            target = match.group(1).strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            candidate = (root / PurePosixPath(path).parent / relative).resolve()
            try:
                candidate.relative_to(root.resolve())
            except ValueError:
                out.append(Finding(
                    path, line_no, "P05", f"Relative link {target} escapes the repository root.",
                    "Use a repository-relative path that stays inside the checkout.",
                ))
                continue
            if not candidate.exists():
                out.append(Finding(
                    path, line_no, "P05", f"Relative link target {target} does not exist in this checkout.",
                    "Correct the target path or restore the referenced file; retain the anchor when applicable.",
                ))


def analyze(
    files: Mapping[str, str],
    changed_paths: Iterable[str],
    *,
    all_paths: Iterable[str] = (),
    added_lines: Mapping[str, list[str]] | None = None,
    added_line_numbers: Mapping[str, list[int]] | None = None,
    root: Path | None = None,
) -> list[Finding]:
    """Analyze in-memory repository files; shared by CLI and deterministic unit tests."""
    changed = set(changed_paths)
    paths = set(all_paths) | set(files)
    additions = added_lines or {path: value.splitlines() for path, value in files.items()}
    findings: list[Finding] = []

    for path in sorted(paths):
        if Path(path).name.lower() in BLOCKED_BASENAMES:
            findings.append(Finding(
                path, 1, "P02",
                f"Restricted/licence-sensitive raw dataset {Path(path).name} is present in the repository tree.",
                "Remove the raw file. Keep source links, credits, checksums and permitted aggregate outputs only.",
            ))

    for path in sorted(changed):
        text = files.get(path)
        if text is None:
            continue
        suffix = Path(path).suffix.lower()
        tooling = path.startswith(("tests/", "test/", "scripts/"))
        if suffix in {".py", ".md"} and not tooling:
            check_segmentwhale(path, text, findings)
            check_count_drift(path, text, findings)
            added_text = "\n".join(additions.get(path, text.splitlines()))
            verification_material = "\n".join(
                value for name, value in files.items()
                if name.endswith((".sha256", ".py", ".md"))
            )
            check_source_hashes(
                path, added_text, files.get("SOURCES.md", ""), findings,
                (added_line_numbers or {}).get(path),
                all_paths=paths,
                verification_material=verification_material,
            )
            if suffix == ".py":
                check_intervals(path, text, findings)
                check_shape_dedup(path, text, findings)
                check_bootstrap(path, text, findings)
                check_overlap_groups(path, text, findings)
        if path in RECORD_FILES:
            current_line_numbers = (added_line_numbers or {}).get(path)
            check_tables(path, text, findings, current_line_numbers)
            if root is not None:
                check_links(path, text, additions.get(path, []), root, findings)
        check_cli_replay(path, files, findings)

    check_readme_no_change(files, changed, additions, findings)
    return sorted(set(findings))


def git_changed(root: Path, base: str) -> tuple[list[str], dict[str, list[str]], dict[str, list[int]]]:
    name_result = subprocess.run(
        ["git", "diff", "--diff-filter=ACMRT", "--name-only", f"{base}...HEAD"],
        cwd=root, text=True, capture_output=True, check=True,
    )
    changed = [value for value in name_result.stdout.splitlines() if value]
    diff = subprocess.run(
        ["git", "diff", "--unified=0", f"{base}...HEAD", "--", *changed],
        cwd=root, text=True, capture_output=True, check=True,
    ).stdout
    additions: dict[str, list[str]] = {}
    line_numbers: dict[str, list[int]] = {}
    current = None
    new_line = 1
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
            additions.setdefault(current, [])
            line_numbers.setdefault(current, [])
        elif line.startswith("@@"):
            header = re.search(r"\+(\d+)(?:,\d+)?\s+@@", line)
            if header:
                new_line = int(header.group(1))
        elif line.startswith("+") and not line.startswith("+++") and current:
            additions[current].append(line[1:])
            line_numbers[current].append(new_line)
            new_line += 1
    return changed, additions, line_numbers


def read_repository(root: Path) -> tuple[dict[str, str], set[str]]:
    files: dict[str, str] = {}
    paths: set[str] = set()
    for current, dirs, names in os.walk(root):
        dirs[:] = sorted(value for value in dirs if value not in IGNORED_DIRS)
        for name in sorted(names):
            full = Path(current) / name
            relative = full.relative_to(root).as_posix()
            paths.add(relative)
            if full.is_symlink() or full.stat().st_size > 2_000_000:
                continue
            try:
                files[relative] = full.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
    return files, paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository checkout (default: current directory)")
    parser.add_argument("--base", help="Git base ref; inspect changed files in BASE...HEAD")
    parser.add_argument("--strict", action="store_true", help="return exit status 1 when any advisory finding exists")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    started = time.perf_counter()
    files, paths = read_repository(root)
    try:
        if args.base:
            changed, additions, added_line_numbers = git_changed(root, args.base)
        else:
            changed = sorted(files)
            additions = {path: value.splitlines() for path, value in files.items()}
            added_line_numbers = {path: list(range(1, len(value.splitlines()) + 1)) for path, value in files.items()}
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"ERROR: unable to determine changed files against {args.base!r}: {exc}", file=sys.stderr)
        return 2
    findings = analyze(files, changed, all_paths=paths, added_lines=additions, added_line_numbers=added_line_numbers, root=root)
    for finding in findings:
        print(f"{finding.path}:{finding.line}: {finding.rule}: {finding.message}")
        print(f"  Fix: {finding.fix}")
    elapsed = time.perf_counter() - started
    print(f"PR guardrails: {len(findings)} finding(s), {len(changed)} changed file(s), {elapsed:.3f}s; advisory only")
    return 1 if args.strict and findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
