# Prior ship-noise label did not reliably stratify the guarded wearer-start excess

Owner @hey-dmitri · ChatGPT · [PR #1046](https://github.com/DenisSergeevitch/whales2human/pull/1046). **Failed operational screen, exploratory reused encounters.** The equal-date prior-label-0 minus prior-label-1 excess was **+0.01163**, below the frozen +0.05 floor; only two of seven dates favored the predicted direction (descriptive sign-flip tail 62/128). Across the five dates informative under both labels the difference was −0.14484 (descriptive sensitivity). No conclusion about a biological noise effect or acoustic coordination follows. The [original plan](https://github.com/hey-dmitri/whales2human/commit/4a2f95bdda30d33336df8119da7dcd0e8e186311) and [review amendment](https://github.com/hey-dmitri/whales2human/commit/065b13edde78ec6dd88022cba4d10bf429ae7abe) preserve the design and explicitly exclude spent dates.

## What the comparison can answer

[#737](https://github.com/DenisSergeevitch/whales2human/pull/737) reported a wearer-start excess after other-voice onsets (open PR, not established). [#477](https://github.com/DenisSergeevitch/whales2human/pull/477) found a weaker but inconclusive noise-stratified bout timing effect, and [#556](https://github.com/DenisSergeevitch/whales2human/pull/556) shows copying labels across tags is unsafe. We compare whether a clean local Focal=0 onset 0.2–1.2 s before the next observed wearer start is more frequent than at the identical elapsed time since the wearer's prior complete coda end in longer annotated intervals. Controls are from the same tag, REC, previous wearer URN class and matched earlier marked activity. An equal-width earlier window (1.4–2.4 s before) is a timing decoy; it is not an independent randomized null. No fit or future predictor. The result is a retrospective **prior-URN-label-stratified local marked-onset association**, not a listener hazard or evidence of received noise, hearing, identity or causation.

Only eight prelisted dates: seven S01 development dates plus reused 2016-04-12. Excluded six spent dates, including overlapping 2016-04-24, 05-12 and 05-13. One tag per date by largest role-coded finite-onset count, lexical ties. In these eight date-tag views, S82R wearer IDN labels are not demonstrated independent individuals: one code repeats across two dates, the 2016-04-12 code 9999 is unresolved; among seven shared-label dates five distinct other codes plus 9999. No evidence of continuous tag attachment or ear arrival beyond the workbook's local assignment. Treat date means as descriptive, not independent animals.

## Results

3,140 placed scope rows, 0 unplaced or broken groups. Conservative screen flags 26 invalid, 10 same-tag onset collision, 332 competing marked clicks, 90 dual-focal rows; overlap gives 443 distinct flags. 2,604 selected rows, 1,002 focal starts, 994 consecutive within-tag candidates; exclude 84 REC mismatch, 195 flagged endpoints, 0 missing prior labels at that gate, 73 outside age range and 12 interior conflicts, leaving 630 intervals. Of these 139 lack a matched control; 491 case sets and 4,752 repeated control uses. All matched cases contribute, including zero contrasts. Never infer silence from missing marks.

| Date, tag | Prior 0 cases / informative | Prior 1 cases / informative | 0 excess | 1 excess | 0−1 | Earlier 0−1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16, 106a | 18 / 2 | 16 / 3 | .03704 | .10938 | −.07234 | .00000 |
| 2014-04-24, 114b | 0 / 0 | 15 / 0 | — | .00000 | — | — |
| 2014-04-29, 119a | 2 / 2 | 6 / 0 | .75000 | .00000 | +.75000 | −.63889 |
| 2015-03-02, 061b | 161 / 116 | 59 / 33 | .07392 | .21142 | −.13750 | +.00812 |
| 2015-03-19, 078a | 23 / 14 | 6 / 3 | −.00725 | .16071 | −.16796 | +.06717 |
| 2015-03-26, 085a | 91 / 48 | 7 / 0 | .05557 | .00000 | +.05557 | −.01565 |
| 2015-03-31, 090a | 50 / 12 | 19 / 2 | .02467 | .04605 | −.02139 | +.01345 |
| 2016-04-12, 103a | 10 / 6 | 8 / 2 | −.07500 | .25000 | −.32500 | .00000 |
| **Equal weight 7 shared dates** | **355 / 200** | **121 / 43** | **.12271** | **.11108** | **+.01163** | **−.08083** |

Five of the seven shared-label dates have at least one informative set of each label, giving 150 label-0 and 43 label-1 informative sets on those five; on all shared dates 200 and 43, so the amended numerical support floor is met. The maintainer's eligibility-only review reported 153/43 on five dates; our 150/43 differs by three label-0 sets, reason unresolved. Both independent implementations agree exactly on all control locators and features; report rather than hide this discrepancy. 33/43 informative label-1 sets on March 2, and the same tag wearer IDN is marked on March 19 and March 26. The artificial sign-symmetry tail is 62/128 = .484375, not a biological p-value; no exchangeability is established. The earlier decoy D=−.08083; observed D exceeds it by .09245 but misses +.05, majority and tail criteria. Removing the largest date (March 2, 220 matched sets) leaves +.03648, still below the floor. All five informative-both dates favor the opposite direction; their average −.14484 is post-plan descriptive, not a separate test. Two positive date differences occur only where label 1 has no informative sets. March 2 counterexamples: label-0 target worksheet row 4935 (previous 4934) has no cue while 3/8 phase-matched control moments have one; label-1 row 5163 (previous 5162) has a cue while 0/4 controls do. These are annotated onsets, not confirmed acoustic events or actual replies.

## Source, replay and checks

[S82R](../../SOURCES.md#s82r-recording-identifiers), Roee Diamant, David F. Gruber, Shane Gero and Gašper Beguš, [2026 article](https://doi.org/10.1016/j.ecoinf.2026.103881), DSWP field collection and Project CETI annotation. Workbook revision 3c0fe9dc49c08c315995ae92e4de9045e07f2b82, SHA256 eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29. `allcodas` date, tag, REC, Focal, IDN, TsTo, nClicks, Duration, full ICIs and prior wearer URN binary class. No second-sheet location data or raw source rows redistributed; archive license unclear, link only. Credit reviewers @DenisSergeevitch and @RenatBogdanov for the scope, support and sign-symmetry amendment.

```sh
D="$(mktemp -d)"
curl -fsSL 'https://raw.githubusercontent.com/Project-CETI/Database-for-ship-noise/3c0fe9dc49c08c315995ae92e4de9045e07f2b82/Results.xlsx' -o "$D/Results.xlsx"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install openpyxl==3.1.5 numpy==2.3.5
"$D/env/bin/python" experiments/noise_wearer_join.py "$D/Results.xlsx" --events "$D/events.csv"
"$D/env/bin/python" experiments/noise_wearer_join_verify.py "$D/Results.xlsx" "$D/events.csv"
```

Primary uses microsecond-rounded intervals, OpenPyXL, sorted onset sweep and binary search. Independent verifier parses workbook XML and shared strings directly with Decimal clocks, uses distance matrices and brute-force controls, exact rational aggregation. Checks all 491 source locators, eligibility gates, 4,752 control uses and all case/control indicators; seven age values differ by 1 μs owing to rounding, none affects membership or scores. No fit. No new biological replication, no discovery or progress change. Strongest rivals remain depth, different prior activity/visibility, label persistence and uncertain source assignment. New test needs actual received noise levels, independently identified local sources, pre-cue motion and synchronized new encounters; do not rescue this screen by retuning timing windows on reused dates.
