"""Read-only validator calibration against a frozen sample of recent open upstream PRs.

Fetches public refs into temporary git worktrees and runs the validator against each
PR's actual tree. It reads code as text only; it never imports or executes PR code,
downloads source datasets, or posts comments.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

PR_NUMBERS = (331, 333, 280, 363, 300, 408, 406, 138, 124, 407, 405, 348)
FINDING = re.compile(r"^([^:\n]+):(\d+):\s+([MP]\d{2}):\s+(.+)$")


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=repo, text=True, capture_output=True, check=True
    )
    return result.stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", default="upstream/main")
    parser.add_argument("--prs", nargs="*", type=int, default=list(PR_NUMBERS))
    args = parser.parse_args()
    root = args.root.resolve()
    validator = root / "scripts" / "validate_pr_guardrails.py"
    if not validator.is_file():
        raise SystemExit(f"missing validator: {validator}")
    git(root, "rev-parse", "--verify", args.base)

    total_findings: Counter[str] = Counter()
    flagged_prs: list[int] = []
    errors = 0

    with tempfile.TemporaryDirectory(prefix="w2h-live-pr-calibration-") as tmp:
        tmp_root = Path(tmp)
        for number in args.prs:
            ref = f"refs/calibration/pr-{number}"
            worktree = tmp_root / f"pr-{number}"
            try:
                git(root, "fetch", "--quiet", "upstream", f"refs/pull/{number}/head:{ref}")
                git(root, "worktree", "add", "--quiet", "--detach", str(worktree), ref)
                result = subprocess.run(
                    [
                        sys.executable, "-I", str(validator),
                        "--root", str(worktree), "--base", args.base,
                    ],
                    cwd=root, text=True, capture_output=True, check=False,
                )
                if result.returncode not in (0, 1):
                    errors += 1
                    print(f"PR #{number}: ERROR (validator exit {result.returncode})")
                    print(result.stderr.strip())
                    continue
                lines = result.stdout.splitlines()
                findings = []
                for line in lines:
                    match = FINDING.match(line)
                    if match:
                        findings.append(match.groups())
                        total_findings[match.group(3)] += 1
                if findings:
                    flagged_prs.append(number)
                print(f"\n=== PR #{number} ===")
                print(f"Findings: {len(findings)}")
                for path, line_no, rule, message in findings:
                    print(f"{path}:{line_no}: {rule}: {message}")
                summary = next((line for line in lines if line.startswith("PR guardrails:")), "")
                print(summary)
                if result.stderr.strip():
                    print("stderr:", result.stderr.strip())
            except subprocess.CalledProcessError as exc:
                errors += 1
                print(f"PR #{number}: ERROR running {exc.cmd}: {exc.stderr}")
            finally:
                if worktree.exists():
                    subprocess.run(
                        ["git", "worktree", "remove", "--force", str(worktree)],
                        cwd=root, text=True, capture_output=True, check=False,
                    )
                subprocess.run(
                    ["git", "update-ref", "-d", ref],
                    cwd=root, text=True, capture_output=True, check=False,
                )

    print("\n=== LIVE PR CALIBRATION SUMMARY ===")
    print(f"PRs sampled: {len(args.prs)}")
    print(f"PRs with any finding: {len(flagged_prs)} ({', '.join('#'+str(n) for n in flagged_prs) or 'none'})")
    print("Finding counts by rule: " + (", ".join(f"{key}={value}" for key, value in sorted(total_findings.items())) or "none"))
    print(f"Fetch/validator errors: {errors}")
    return 0 if errors == 0 else 0  # advisory calibration must never block the branch


if __name__ == "__main__":
    raise SystemExit(main())
