# T03 plan · Is the annotated ending a silence for the whale?

**Frozen before any post-ending silence was tabulated.**
Plan commit placeholder: recorded in the local branch `t03-silence-after-endings`
before the analysis script produced its first output. Data examined before
freezing: file structure and columns of S01 and S05 (REC/Whale/TsTo,
Recording/SegmentWhale/TfS, ICI columns), the W01 baseline replay
(71/74, 268/285, 10/13, 79/84), date inventories of S02/S03, and the open
T03 PRs #7 and #107. No post-ending interval has been measured yet.

## Goal

Two explanations of [W01](../../discoveries/closing.md) make different
predictions:

- **B (biological ending).** The slowdown cue near the end of a rapid
  sequence marks the end of a vocal act for the whale itself. After the last
  click of such a coda the same animal stays silent for a while.
- **A (annotation boundary).** The rule partly predicts where annotators cut
  the run into rows. If so, the post-"ending" silence measured on the same
  animal should be no longer than the silence after codas that ended
  without the cue — annotators cut at similar small gaps everywhere.

## Unit, scope and eligibility

- Unit of analysis: **one coda** of an identified role (whale) inside one
  recording (S01) or one encounter segment (S05), and the **silence that
  follows it on the same role**: from the last click of the coda to the
  first click of the role's next annotated coda in the same recording
  (S05: within the same 17-segment encounter, using segment-continuous
  TfS). A coda with no following coda of that role in the recording is
  right-censored ("no follow-up").
- Sources: S01 (seven development dates only, per the date rules; other
  S01 dates are spent) and S05 (all 17 segments, one encounter). S02 and
  S03 lack per-coda timestamps and roles, so they cannot support this test;
  they are not used here.
- Eligibility: the coda must have **at least 3 clicks** and a **follow-up
  coda of the same role** in the same recording. The follow-up is allowed
  to be the next row of that role regardless of gap size; the silence is
  measured, not scored, at this stage.
- The W01 trigger definition follows [closing.py](../../experiments/closing.py)
  verbatim: first gap ≥ 100 ms at click 9 or later, eligible opening
  (first 8 gaps ≥ 15 ms, first two ≤ 230 ms, opening median 30–60 ms).
  A coda is a **trigger coda** if the rule fires inside it (i.e. the first
  ≥100 ms gap occurs at position ≥ 9). The two-click allowance defines
  "at most two more clicks". A coda is a **true W01 case** if the rule
  fires and the sequence ends within two clicks of the trigger gap. Codas
  that abstain (no ≥100 ms gap at click 9+) are **non-trigger codas**.
- Groups: recording date (S01) / the single encounter date (S05). All views
  of one exchange stay together.

## Predictions

P1 (main, directional). In trigger codas where the rule forecast an
ending within two clicks (W01 hits), the same role's next coda should start
**later** than after non-trigger codas of the same role in the same
recording, if the ending is real for the whale: a triggered whale pauses.

Predicted effect direction: post-ending silence of W01-hit trigger codas >
median silence of that role's non-trigger codas in the same recording.
Effect size that matters: median difference ≥ 25% of the role's median
non-trigger silence, sustained across the majority of the eligible dates.

P2 (control). If the ending is a boundary artifact, then the post-ending
silence should be **equal** in trigger-hit and non-trigger codas (annotators
cut at similar small gaps everywhere), and any observed W01 advantage would
come from the selection of what becomes a "next row" rather than from the
whale's behavior.

P3 (mechanism, exploratory). The same-role next-coda lag should also be
larger after the ending than the typical inter-coda interval of that role
when no 100 ms gap occurred, and the effect should not reduce to "long
codas are followed by long silence" (codas ending in the bottom of a long
coda are followed by breaths: we check length-matched controls).

P3 control (length). Trigger codas are longer (they must reach ≥9 clicks).
Silence after a coda could grow with coda click-count in general. To
separate the trigger from length, compare each trigger-hit coda's
post-ending silence with the post-coda silence of same-role codas of
similar length (±2 clicks, any non-trigger coda with ≥9 clicks or the
nearest in length), within the same recording.

## Score, comparison and uncertainty

- Primary score: median post-ending silence of W01-hit trigger codas
  (S01 and S05 separately), in seconds.
- Comparison 1 (within-role): for each W01-hit trigger coda, the median
  post-coda silence of the same role's non-trigger codas within the same
  recording (needs ≥1; excluded otherwise).
- Comparison 2 (length-matched): median post-coda silence of same-role
  codas within the same recording with a similar length (see P3 control).
- Uncertainty: date-level breakdown (S01 has 7 dates; S05 is 1 date =
  one encounter), bootstrap over recordings/roles, and a sign test on
  matched pairs at the recording-role level.
- Exclusions reported: roles with no follow-up codas, right-censored
  codas, trigger codas where the rule fired but >2 clicks remained
  (3+ remaining = "contradiction" cases kept visible), "no follow-up"
  counts.
- All numbers computed with code; every median reported with the number
  of codas behind it.

## What would make the prediction fail

- The within-role comparison shows no difference in the predicted
  direction (post-ending silence not larger than after non-trigger codas):
  **A (annotation boundary) wins** on this test.
- The difference exists but is smaller than 25% of the role's median
  non-trigger silence on the majority of dates: inconclusive.
- The length-matched comparison cancels the effect: the trigger does not
  add silence beyond what coda length predicts → the biological claim
  weakens to "long codas are followed by pauses".
- Data insufficiency: if fewer than 10 W01-hit trigger codas with same-role
  follow-up exist per source, the test is underpowered for that source.

## Rival explanations and guards

- **Rival 1: annotator cut rule.** Annotators may cut at gaps ~ 100 ms
  everywhere, making all post-coda silences similar. Guard: compare
  trigger-hit vs non-trigger within the same role and recording; if the
  annotation-cut hypothesis is true, medians should be similar.
- **Rival 2: coda length.** Longer codas → longer following silence.
  Guard: length-matched comparison 2.
- **Rival 3: role autocorrelation.** The same role pauses because it just finished
  a long vocal bout, independent of any cue. Guard: comparison uses only
  non-trigger codas of the same role in the same recording as the baseline,
  so bout-level pauses affect both sides.
- **Rival 4: overlapping voices / echo.** S05 has multi-whale segments;
  echo intervals are small (<15 ms). Guard: report the three S05 rows with
  internal zeros as ambiguous and keep them visible in output.
- **Rival 5: missing coverage.** Absent annotation cannot prove silence
  (repo rule). Guard: only in-recording follow-ups count; the censored
  ("no follow-up") fraction is reported; no silence is inferred from a
  missing next row.
- Reproduction rule: the W01 eligibility and trigger definition must
  reproduce the published counts (71/74, 79/84 for S01/S05) before any
  silence measurement is believed.

## Verification

- One command from the repo root:
  `python3 -I experiments/ending_silence.py <S01csv> <S05csv>`
  printing the W01 replay counts, the eligibility funnel, silence
  medians, comparisons and date breakdown.
- All arithmetic is done by the script; the report quotes only printed
  numbers. A second recount of decisive cases from source rows is planned
  in the analysis (self-check mode) built into the same script.
- Expected numeric sanity checks: total S01 development-date codas
  (2,381 rows / 7 dates), S05 (5,731 rows / 1 encounter); W01 counts match
  the launch values.

## Decision

- If P1 holds with the stated effect size on the majority of dates and the
  length control does not cancel it: the ending is followed by a real
  per-role pause → supports the biological reading within these
  collections; W01's ending forecast gains independent in-annotation
  support, and the next test is audio verification of a sample of
  boundaries.
- If P2 holds (no difference): the ending forecast partially anticipates
  the annotation boundary → T03 resolved toward A for these collections;
  W01 remains an annotation-level forecast; recommend audio checks.
- Either way, update endings.md, LOG.md, SOURCES.md use log, README
  discovery line, and the two open T03 PRs (#7, #107) are linked as
  related work with a different method (annotation flow) vs audio (#7) and
  row merging (#107).

## Exploratory status

The W01 rule itself was chosen using Caribbean data (repo states this).
This analysis is an independent check of what the boundary means, not a
new rule selection. No threshold in this plan was tuned on outcomes; the
25% effect-size bar, 15 ms echo floor, 3-click minimum and ±2 click
length window were fixed before tabulating any post-ending silence.
