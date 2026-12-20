"""Frozen, data-free historical-pattern benchmark for the PR guardrail validator."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.validate_pr_guardrails import analyze  # noqa: E402


@dataclass(frozen=True)
class Case:
    name: str
    provenance: str
    files: dict[str, str]
    changed: tuple[str, ...]
    expected: tuple[str, ...] = ()
    all_paths: tuple[str, ...] = ()
    added: dict[str, list[str]] | None = None


CASES = (
    Case("R01_label_identity", "pre-correction #88 claim / corrected by #159", {
        "theories/failed/third-click.md": "S05 SegmentWhale labels identify the same caller across calls.\n",
    }, ("theories/failed/third-click.md",), ("M01",)),
    Case("R02_negative_gap", "#149 inline review: after < w included negative overlaps", {
        "experiments/followup.py": "def is_resumption(after, w):\n    return after < w\n",
        "experiments/README.md": "python -I experiments/followup.py input.csv\n",
    }, ("experiments/followup.py",), ("M02",)),
    Case("R03_shape_only_dedup", "#222 / issue #173: ICI-shape cross-window deletion", {
        "experiments/analysis.py": "def dedup_cross_window(rows):\n    return [r for r in rows if shape_signature(r) not in seen]\n",
        "experiments/README.md": "python -I experiments/analysis.py input.csv\n",
    }, ("experiments/analysis.py",), ("M03",)),
    Case("R04_row_bootstrap", "#222 / issue #173: coda-level uncertainty resampling", {
        "experiments/analysis.py": "def bootstrap_ci(ratios):\n    return random.choices(ratios, k=len(ratios))\n# The plan specifies encounter-cluster uncertainty.\n",
        "experiments/README.md": "python -I experiments/analysis.py input.csv\n",
    }, ("experiments/analysis.py",), ("M04",)),
    Case("R05_overlapping_baseline", "#222 / issue #173: hit subset compared with all transitions", {
        "experiments/analysis.py": "after_hit = [x for x in transitions if x.hit]\nbase_after = all_transitions\ncompare(after_hit, base_after)\n",
        "experiments/README.md": "python -I experiments/analysis.py input.csv\n",
    }, ("experiments/analysis.py",), ("M05",)),
    Case("R06_unreconciled_count", "#222 / issue #173: frozen-plan row-count drift", {
        "experiments/audit.md": "The frozen plan expected 2381 rows. The observed count was 2748 rows. The selection funnel gives no reason for the difference.\n",
    }, ("experiments/audit.md",), ("M06",)),
    Case("R07_readme_review_note", "#149/#159 maintainer review instruction", {
        "README.md": "# Discoveries\n\n| Finding | Evidence |\n| --- | --- |\n",
        "DISCOVERY_REVIEWS.md": "*Reviewed 2026-12-21 in [#999](https://github.com/x/y/pull/999). No discovery changed.*\n",
    }, ("README.md", "DISCOVERY_REVIEWS.md"), ("P01",), added={
        "README.md": ["| Finding | Evidence |", "| --- | --- |"],
        "DISCOVERY_REVIEWS.md": ["*Reviewed 2026-12-21. No discovery changed.*"],
    }),
    Case("R08_raw_source_file", "SOURCES.md policy: raw S01/S05 files are linked, not bundled", {
        "data/Haifa_annotations.csv": "raw data is intentionally not fixture-copied\n",
    }, (), ("P02",), all_paths=("data/Haifa_annotations.csv",)),
    Case("R09_malformed_log_row", "upstream LOG.md Open tracks table: duplicated F05 contribution row", {
        "LOG.md": "| ID | Take on | Evidence | Owner and PR |\n| --- | --- | --- | --- |\n| F05 · [#140](https://github.com/x/y/pull/140) | [Calibrate](experiments/listener-sensitivity.md) | Diagnostic | @ormeilu · [#140](https://github.com/x/y/pull/140) |\n| 2026-12-20 | [F05](experiments/listener-sensitivity.md) | @ormeilu | [#140](https://github.com/x/y/pull/140) | Calibrate | evidence | decision | sources |\n",
    }, ("LOG.md",), ("P05",)),
    Case("C01_clean_151", "merged #151: negative result, source hashes and exact replay", {
        "experiments/duration_before_entry.py": "# Uses a pinned external data file; hashes are in SOURCES.md.\n",
        "SOURCES.md": "## S19A\nSHA-256 " + "a" * 64 + "\n",
        "experiments/README.md": "python -I experiments/duration_before_entry.py $D/input.csv\n",
    }, ("experiments/duration_before_entry.py",)),
    Case("C02_clean_159", "merged #159: labels reconstructed, identity interpretation withdrawn", {
        "theories/failed/third-click.md": "All S05 SegmentWhale labels are reconstructed from timing and row order. A repeated label is not evidence that the same caller made separate calls.\n",
    }, ("theories/failed/third-click.md",)),
    Case("C03_clean_167", "merged #167: S05 SegmentWhale explicitly an overlap index, not caller continuity", {
        "experiments/moved_boundary.md": "S05 SegmentWhale is an overlap index, not caller continuity. The reanalysis is annotation-level only.\n",
    }, ("experiments/moved_boundary.md",)),
    Case("C04_clean_306", "merged #306: dated no-discovery review without README table edit", {
        "DISCOVERY_REVIEWS.md": "*Reviewed 2026-12-21 in [#306](https://github.com/x/y/pull/306). No discovery changed.*\n",
    }, ("DISCOVERY_REVIEWS.md",), added={"DISCOVERY_REVIEWS.md": ["*Reviewed 2026-12-21 in [#306](https://github.com/x/y/pull/306). No discovery changed.*"]}),
    Case("C05_clean_387", "merged #387: clean transfer comparison and next step", {
        "theories/current/gap-transfer.md": "The transfer comparison was inconclusive; the next test needs multiple senders and independent source assignment.\n",
    }, ("theories/current/gap-transfer.md",)),
)


def run() -> int:
    started = time.perf_counter()
    true_positive = false_negative = false_positive = clean = 0
    details = []
    for case in CASES:
        findings = analyze(
            case.files, case.changed, all_paths=case.all_paths,
            added_lines=case.added or {path: value.splitlines() for path, value in case.files.items()},
        )
        actual = {finding.rule for finding in findings}
        if case.expected:
            caught = bool(actual.intersection(case.expected))
            true_positive += int(caught)
            false_negative += int(not caught)
            status = "CAUGHT" if caught else "MISSED"
        else:
            clean += 1
            false_positive += int(bool(findings))
            status = "CLEAN" if not findings else "FALSE_POSITIVE"
        details.append((case.name, status, ",".join(sorted(actual)) or "—", case.provenance))

    bug_rate = true_positive / (true_positive + false_negative) if true_positive + false_negative else 1.0
    fp_rate = false_positive / clean if clean else 0.0
    for name, status, rules, provenance in details:
        print(f"{name:28} {status:15} rules={rules:12} # {provenance}")
    print(f"Historical positives caught: {true_positive}/{true_positive + false_negative} = {bug_rate:.1%}")
    print(f"Clean controls with findings: {false_positive}/{clean} = {fp_rate:.1%}")
    print(f"Elapsed: {time.perf_counter() - started:.3f}s")
    passed = bug_rate >= 0.75 and fp_rate <= 0.20
    print("Frozen benchmark: " + ("PASS" if passed else "FAIL") + " (>=75% catch; <=20% false-positive rate)")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(run())
