# T03 audit plan · Same-role ending-silence analysis

**Type: post-hoc methodological audit, exploratory.** This plan is written after reading the submitted `ending_silence.py`, its frozen plan, saved-result claims transcribed in upstream issue #173, and the audit findings in that issue. It is not a preregistration of a new biological test and cannot turn the already-inspected S01/S05 observations into confirmation.

Owner: @RenatBogdanov. Parent: [T03](../theories/current/endings.md). Audit target: the separate `t03-silence-after-endings` branch in the contributor fork and [upstream issue #173](https://github.com/DenisSergeevitch/whales2human/issues/173).

## Questions this audit will answer

1. Does the original S01 row funnel explain the mismatch between the frozen plan's 2,381 rows and the script's 2,748 rows?
2. Do the reported 11 cross-window drops correspond to duplicate observations, or merely to similar gap shapes at different absolute start times?
3. What do the same-annotated-label inter-annotation lags look like when those unsupported drops are not made?
4. Does the result survive aggregation at the declared role-window / date levels, rather than treating individual codas as independent?
5. Is the next-coda-type comparison disjoint, and can it support an inferential test given serial dependence?
6. Which sub-0.6 s S01 W01-hit lags need audio review, and how should they be described?
7. Can a second parser and scorer, written independently from the submitted script, reproduce the corrected counts?

## Data and scope

- S01: the pinned Sharma et al. dialogue CSV at the version and SHA-256 recorded in `SOURCES.md`; only the seven W01 development dates in `experiments/closing.py`. The six spent dates are excluded from scored comparisons. The full 13-date count, if reported, is descriptive only.
- S05: the pinned Haifa annotation CSV and SHA-256 in `SOURCES.md`; all 17 recording segments, one encounter. Each segment's `TfS` clock is treated as local to that segment unless source documentation establishes otherwise.
- No source CSV, audio, or third-party workbook is copied into the repository.
- Reproduce W01 launch counts before interpreting the audit: S01 71/74, S05 79/84. A mismatch stops the analysis.

## Operational definitions

- An observation is a row in the annotation table. For this report, use **annotated label/role** and **inter-annotation interval**. Do not equate `Whale` or `SegmentWhale` with a known individual.
- An inter-annotation interval is the next same-label row's start minus the current row's last annotated click, within the same recording window/segment. Negative or zero values are overlaps/anomalies, not positive post-ending lags. Rows without a following same-label row in that window are censored, not silent.
- Preserve the repository's existing W01 cross-tag duplicate rule for exact comparability. Do **not** make an additional cross-window deletion on gap-shape similarity alone. Any candidate duplicate must be supported by overlapping absolute time / event locators, not just a similar rhythm.
- Keep S05 `SegmentWhale` explicitly described as an overlap-layer/index label, not caller identity. S05 can only provide within-layer descriptive sensitivity; it cannot be compared to S01 as a same-caller floor.
- A W01 hit is an eligible call whose first gap >=100 ms at click nine or later leaves at most two annotated clicks. A non-trigger comparison row is an eligible or ordinary row with no such trigger; triggered misses are kept separate.

## Audit outputs fixed in advance

1. Full S01 row-selection funnel: all CSV rows, seven development dates, nonempty role labels, coda length >=3, W01-eligible rows, trigger hits, trigger misses, abstentions, and rows with observed/censored same-label follow-up. Explain 2,381 vs 2,748 without changing the frozen source or date rules.
2. Count the cross-window shape-matched candidates, show their absolute start times and windows, and report how many are actually time-overlapping. Retain all non-overlapping events.
3. Recompute same-label lag distributions and hit-to-within-role-baseline ratios. Show counts at coda, role-window, and date level. Individual-coda bootstrap intervals and individual-coda sign tests are not used as inferential evidence.
4. For S01, report all seven date summaries and leave-one-date-out sensitivity. Any cluster bootstrap resamples dates first and role-window units within dates; it is descriptive because there are only seven development dates. For S05, report segment/label summaries descriptively and do not treat 17 segments as independent encounters.
5. For next-coda-type transitions, compare disjoint previous-hit and previous-non-hit groups. Report counts only; no Fisher p-value is used because transitions are serially dependent.
6. Report observed counts for lags <0.3, <0.6 and <1.0 s, and list every S01 hit candidate under 0.6 s. Treat consecutive candidates in one window/role as a cluster for interpretation, not independent boundary examples.
7. An independent checker parses raw source columns separately from the primary scorer and asserts key counts, row funnels, and decisive lag candidates. Agreement on shared source data is calculation verification, not biological replication.

## Claim limits

This audit can correct an annotation-table calculation and qualify an exploratory comparison. It cannot establish that an animal paused, that the label identifies one whale, that no unannotated click occurred, or that W01 predicts a recipient's behavior. Audio review of the short-join candidates and independently annotated encounters remain necessary. S01 development dates have already been used for W01 and other analyses; there is no untouched biological replication here.

## Submission handling

Keep the earlier plan and original scores visible. Do not rewrite the old plan or relabel post-hoc changes as preregistered. Link the audit to #149, #167, #107 and issue #173. Update README, LOG and SOURCES only after the actual PR number exists; leave every discovery unchanged unless evidence warrants a specific qualification.
