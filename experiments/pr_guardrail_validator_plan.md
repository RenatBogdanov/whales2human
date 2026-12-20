# PR & methodology guardrail validator — frozen evaluation plan

**Plan frozen:** 2026-12-21  
**Owner:** @RenatBogdanov  
**Branch:** `infra-pr-guardrail-validator`  
**Evaluation base:** upstream `main`, `cedd3293cae4dae9f9f2bc6c4637d60b61572e89`  
**Scope:** repository hygiene and methodological review cues only; no new biological claim and no source-data redistribution.

This plan is the first commit on the branch. The benchmark labels and acceptance thresholds below are frozen before implementation. Any later change to labels, cases or thresholds must be recorded as a post-plan deviation, not silently folded into the benchmark.

## 1. Empirical failure-mode catalog

The review was grounded in `AGENTS.md`, `CONTRIBUTING.md`, `REVIEW.md`, `LOG.md`, `DISCOVERY_REVIEWS.md`, `SOURCES.md`, `experiments/README.md`, the bundled autoresearch skill, the failed-theory index and the public discussion/diffs for PRs #149, #151, #159, #167, #222, #306 and #387, plus methodology issue #173.

| ID | Failure pattern observed in the history | Evidence and consequence | Intended validator treatment |
| --- | --- | --- | --- |
| M01 | Treating S05 `SegmentWhale` as caller continuity | #159 reconstructed all 5,731 annotation labels from timing and row order at 1 ns precision; those labels do not establish caller identity, and the earlier birth-encounter recipient interpretation was withdrawn. | Warn only when a changed claim/code treats the field as biological caller identity without a nearby qualification; mere mentions or explicitly limited label-level analyses are allowed. |
| M02 | Confusing right-censoring, overlaps and positive intervals | #149 review required `0 <= after < w`; negative gaps are overlaps, and no successor is right-censoring, not a positive interval. | Flag risky interval predicates and require explicit censor/overlap accounting in relevant new analyses. |
| M03 | Shape-only cross-window deletion | #222/#173 review found 11 rows removed by similar ICI shapes despite no absolute-time overlap. | Warn on cross-window/shape dedup without an absolute-time identity/overlap condition. |
| M04 | Wrong unit for uncertainty | #222/#173 review found coda-level resampling where the plan promised cluster-aware uncertainty. | Warn on row/click/coda resampling when the plan/report says cluster, encounter, date or segment is the uncertainty unit. |
| M05 | Overlapping comparison groups | #222/#173 review found a hit-following subset compared with a baseline total containing that subset. | Warn on obvious subset-versus-total comparisons; require disjoint control counts for explicit hit/non-hit comparisons. |
| M06 | Frozen-plan count drift | #222 initially compared non-like-for-like counts; a corrected same-label successor recount left a documented 93-row discrepancy against the historical 2,381 estimate. | Require a visible selection funnel and explicit explanation of frozen-vs-observed count differences; do not infer which count is correct. |
| P01 | README discovery-table misuse | #149/#159 review asked for dated “No discovery changed” history to live in `DISCOVERY_REVIEWS.md`, not the README discovery table. | Warn when the review explicitly says no discovery changed while the discovery table was edited. |
| P02 | Restricted source material in the repository | `SOURCES.md` records S05 CC BY-NC-ND 4.0 and states that source files are linked, not bundled; S01 data are also linked rather than copied. | Hard error for known restricted raw filenames and conservative filename-pattern matches. |
| P03 | Missing source-integrity notes | #151/#159/#222 show pinned inputs, SHA-256 records and explicit checks before reuse. | Warn when changed analysis adds a downloadable data input but no matching source hash/verification note is visible. |
| P04 | Missing replay instructions | #151 and #159 include exact `python -I` replay commands and external-input placement. | Warn when a new/changed experiment script has no exact command in `experiments/README.md` or its linked method page. |
| P05 | Record integrity | `AGENTS.md` requires dated rows in three ledgers; #149/#222 review histories document real merge conflicts across these records. | Check Markdown table row shape and relative/GitHub repository links in changed record files; never rewrite records automatically. |

## 2. Frozen benchmark

The benchmark uses small, data-free fixture excerpts tied to reviewed historical PRs/issues. No CSV, workbook, audio, annotation rows, private paths or credentials are copied into fixtures. Each fixture retains its provenance in its case name and comments.

### Historical positive cases (expected to trigger)

| Case | Provenance | Frozen expected rule |
| --- | --- | --- |
| R01 label-as-identity | Pre-correction #88 claim, corrected by #159 | M01 |
| R02 negative-gap-as-resumption | #149 inline review discussion | M02 |
| R03 shape-only dedup | #222 and #173 review discussion | M03 |
| R04 row-level bootstrap | #222 and #173 review discussion | M04 |
| R05 overlapping baseline | #222 and #173 review discussion | M05 |
| R06 unexplained frozen count | #222/#173 initial and corrected selection-funnel discussion | M06 |
| R07 no-change README edit | #149/#159 maintainer review instructions | P01 |
| R08 raw source file staged | Repository source-handling rule, using the exact S01/S05 filenames from `SOURCES.md` as policy canaries | P02 |

### Historical clean controls (must not be flagged for the targeted rule)

| Case | Provenance | Frozen negative-control rationale |
| --- | --- | --- |
| C01 | Merged #151 | Negative result; precise source attribution and exact replay commands. |
| C02 | Merged #159 final correction | Explicitly limits annotation labels; includes hash and reproducible replay. |
| C03 | Merged #167 | Treats S05 `SegmentWhale` as an overlap index, not caller continuity; reports abstentions and limits. |
| C04 | Merged #306 | Negative/control result with a dated no-discovery review and no README-table update. |
| C05 | Merged #387 | Clean merged transfer audit with explicit comparison and source IDs. |

### Policy canaries (unit coverage, excluded from historical rate denominators)

Separate synthetic canaries will exercise: a missing SHA-256 note, a missing CLI replay command, a malformed Markdown table row, a broken relative link, a censored row collapsed into a positive-interval count, and a raw filename variant. These are tests of explicit repository policy, not claims that each defect occurred in the named PR sample.

## 3. Metrics and acceptance thresholds

- **Bug-catch rate:** historical positive cases that trigger their frozen expected rule / 8. Report both the aggregate and per-rule results.
- **False-positive rate:** clean historical controls that receive any unexpected finding / 5. Also report per-control finding counts. A clean control may contain the historical topic when it is explicitly qualified (for example #159/#167 and `SegmentWhale`); that must not trigger M01.
- **Frozen pass criteria:** bug-catch rate at least 75% (6/8); clean-control false-positive rate at most 20% (1/5); zero false positives on the explicit `SegmentWhale` qualified controls; all policy canaries detected.
- **Operational criteria:** standard-library-only Python, deterministic sorted diagnostics, actionable path/line/fix text, and wall time under 2.0 seconds on the checked-out repository (excluding interpreter startup and CI checkout).
- Findings are advisory. A clean validator run is not evidence that a scientific claim is true, source rights are satisfied, or a PR is mergeable.

## 4. Implementation and replay protocol

1. Implement `scripts/validate_pr_guardrails.py` with no third-party imports. Validate the working tree; when `--base <ref>` is supplied in a Git checkout, limit diff-sensitive checks to changed files from `git diff --name-only <ref>...HEAD`.
2. Add `unittest` tests using temporary fixture trees and data-free excerpts for R01–R08, C01–C05 and the policy canaries. Keep benchmark labels and thresholds above unchanged.
3. Add a benchmark runner that prints the confusion counts, false-positive rate, bug-catch rate, per-case outcomes and elapsed time. The runner must return nonzero when a frozen threshold fails.
4. Add a read-only, non-blocking GitHub Actions workflow. It runs unit tests, benchmark replay and the advisory validator; it has no write token, no raw-data downloads, and does not become a required check.
5. Document audit findings and commands in `experiments/README.md`, append one dated LOG row with the real branch/PR status, and add the required `DISCOVERY_REVIEWS.md` and `SOURCES.md` records only when a real PR number exists. Do not modify the README discovery table because this contribution changes no biological finding.

## 5. Scope exclusions

The validator will not parse raw biological tables, download or hash remote files, decide whether data are licensed, infer whale identities, judge whether an analysis is scientifically valid, or auto-edit the three record files. It reports review cues, not scientific verdicts. It must not scan or execute untrusted PR code. It must not add dependencies, raw data, notebooks or large artifacts.


## Post-freeze benchmark amendment — 2026-12-21

During the final inspection of the upstream LOG.md Open tracks table, an additional concrete defect was found: the second F05 row for #140 has the eight-column Contributions shape but appears inside the four-column Open tracks table (upstream line 54). The exact row is retained as data-free fixture R09 in tests/guardrail_benchmark.py. This addition is logged after the original plan commit; it does not change any acceptance threshold. The implemented benchmark therefore has nine historical positive-pattern fixtures and five clean merged controls. The 75% minimum catch-rate still applies, which requires at least 7/9 cases to be caught. The initial frozen plan's 6/8 count describes the benchmark before R09 and remains preserved above.
