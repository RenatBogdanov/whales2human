# T03 · S05 same-label ending-silence audit

**Status:** post-hoc methodological audit; exploratory, not biological replication.  
**Owner:** @RenatBogdanov. **PR:** [#222](https://github.com/DenisSergeevitch/whales2human/pull/222).  
**Encounter:** 8 July 2023; one birth encounter represented by 17 recording segments.

## Result in one paragraph

The pinned Haifa annotation CSV (5,731 rows; SHA-256 verified against `SOURCES.md`) reproduces the project W01 count: **79/84** triggered calls end within two more annotated clicks. Of those 79 hit rows, 77 have a positive next-row interval for the same `SegmentWhale` label within the same `Recording` segment and a non-trigger baseline. The median hit-to-within-label baseline ratio is **1.019** (77 pairs), close to 1; after aggregating ratios within the 16 segment/label units, the median is **1.230**. A length-matched sensitivity gives **1.914**, but this is still a post-hoc comparison within one annotated encounter. The per-segment results vary materially, and no encounter-level uncertainty interval can be estimated from 17 segments as though they were independent. This is a descriptive annotation-level result, not evidence that an individual whale paused.

## Source verification

- Pinned S05 CSV SHA-256: `a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7` — retrieved from the public Drive link and matched exactly against the pinned SHA-256.
- Official PMC Supplementary Material 1 (.xlsx): 1,037,381 bytes, SHA-256 `b186685bc3d0eee0c188c21e47a23f57044bf6b973e6759e2e2777db8ddf4625`, downloaded from the PMC OA S3 package. This workbook is not the CSV and its hash is not expected to match the CSV; both objects are recorded separately.
- No source CSV or workbook is included in the repository. The reproduction commands retain only aggregate JSON outputs.

## W01 replay and row inventory

| Quantity | Recomputed value |
| --- | ---: |
| Annotation rows | 5,731 |
| Recording segments | 17 |
| Segment × local-label streams | 103 |
| Rows with missing `SegmentWhale` label | 0 |
| Rows with internal zero gap(s) | 3 |
| W01-opening eligible rows | 96 |
| W01 abstentions (no trigger at click 9+) | 12 |
| Triggered rows | 84 |
| W01 hits (at most two more clicks) | **79** |
| Triggered misses (three or more remain) | 5 |

The project scorer's `closing.py --birth` independently reproduces **79/84**. The S05 audit parser also asserts the same counts before interpreting the follow-up intervals. The three rows with internal zero gaps remain flagged as ambiguous annotation rows; they are not silently treated as evidence of a true zero-time acoustic event.

## Same-label inter-annotation intervals

A pair is formed only when the next row with the same local `SegmentWhale` label occurs in the same `Recording` segment. No interval is joined across segments. The interval is the next row's `TfS` start minus the current row's last annotated click time. Nonpositive transitions are excluded from positive-lag summaries and counted separately.

**Important construction limit.** The `SegmentWhale` label is not an independently verified persistent caller identity. As demonstrated in [PR #159](https://github.com/DenisSergeevitch/whales2human/pull/159), all **5,731/5,731** S05 labels can be regenerated from annotation start times and marked click spans using temporal overlap alone; the same reconstruction also reproduces **644/644** birth-encounter forecasts. It uses 1 ns arithmetic resolution; this is computational precision, not recorder or acoustic accuracy. Under this deterministic overlap-chain construction, the next row carrying the same label—and thus the row selected here as a “same-label continuation”—is determined by temporal segmentation itself. The resulting interval is therefore annotation-process-dependent, not an independently verified continuation by the same whale and not evidence of a biological pause. The single-encounter limit remains: all 17 recording segments belong to one birth encounter, not 17 independent encounters.

| Quantity | Recomputed value |
| --- | ---: |
| W01-hit rows | 79 |
| Hit rows with no positive next-row interval in the segment | 2 |
| Hit rows lacking a non-trigger baseline | 0 |
| Scored hit / baseline pairs | **77** |
| Positive non-trigger intervals | 5,546 |
| Median interval after hit | 1.559 s |
| Median hit / within-label baseline ratio (coda-pair weighted) | **1.019** |
| Individual pairs above baseline | 40 / 77 |
| Segment / local-label units | 16 |
| Median after segment/label aggregation | **1.230** |
| Units above 1 after segment/label aggregation | 10 / 16 |
| Length-matched pairs | 77 |
| Median length-matched ratio | **1.914** (47 / 77 above 1) |

The two summaries use different weighting. The coda-pair median is close to 1. The segment/label median is larger because each local label stream receives equal weight after its within-stream median is calculated. Neither estimate treats the 17 segments as independent encounters.

The length-matched sensitivity compares a hit row with non-trigger rows of the same segment and local label within ±2 clicks (or the nearest available length). Its ratio is larger, but it is a post-hoc sensitivity using the same single encounter, not independent confirmation. It does not remove the need for blinded acoustic review or new encounters.

## Variation across segments

| Segment | Rows | Hit pairs | Median hit / baseline |
| --- | ---: | ---: | ---: |
| CETI23-277 | 462 | 3 | 1.288 |
| CETI23-278 | 496 | 0 | — |
| CETI23-279 | 428 | 13 | 0.459 |
| CETI23-280 | 60 | 1 | 0.863 |
| CETI23-281 | 179 | 3 | 2.405 |
| CETI23-282 | 259 | 2 | 0.993 |
| CETI23-283 | 221 | 14 | 1.246 |
| CETI23-285 | 477 | 3 | 1.326 |
| CETI23-286 | 151 | 0 | — |
| CETI23-287 | 506 | 2 | 0.489 |
| CETI23-288 | 235 | 0 | — |
| CETI23-289 | 279 | 0 | — |
| CETI23-290 | 263 | 0 | — |
| CETI23-291 | 80 | 0 | — |
| CETI23-292 | 950 | 28 | 1.604 |
| CETI23-293 | 567 | 5 | 1.297 |
| CETI23-294 | 118 | 3 | 1.019 |

The largest segment, CETI23-292, contributes **28/77** scored hit pairs. Leaving it out moves the coda-weighted median ratio to **0.940**; leaving out CETI23-279 moves it to **1.259**. Across leave-one-segment-out analyses, the coda-weighted median ranges from **0.940 to 1.259**, and the segment/label-weighted median ranges from **1.116 to 1.267**. This is useful sensitivity information, not a substitute for replication across independent encounters.

## Short intervals and boundary-review candidates

| Threshold | After W01 hits | After non-trigger codas |
| --- | ---: | ---: |
| < 0.3 s | 8 / 77 | 516 / 5,546 |
| < 0.6 s | **15 / 77** | 939 / 5,546 |
| < 1.0 s | 29 / 77 | 1,492 / 5,546 |

All 15 hit intervals below 0.6 s remain candidates for audio review. They are listed in the machine-readable output, with segment, local label, source row, hit length and interval. They are not confirmed annotation cuts. The 17 segments form a single encounter, and neighboring rows within one local label stream may be dependent.

## Consecutive hit transitions

The previous-hit and previous-non-hit groups are disjoint:

- Next row is another W01 hit after a W01 hit: **11/77**.
- Next row is a W01 hit after a non-hit row: **66/5,551**.

No Fisher p-value is reported because transitions within the same segment/label stream are serially dependent. This test remains descriptive.

## Verdict and limits

The S05 coda-weighted hit/baseline ratio is close to 1 (**1.019**), while the equal-weight segment/label median is **1.230** and the length-matched sensitivity is **1.914**. Segment results are mixed, and the coda-weighted result changes from 1.019 to 0.940 when the largest hit-contributing segment is left out. This is not a robust, independently replicated effect. The plan's 25% effect-size target is not met by the primary coda-weighted comparison; the length-matched sensitivity is exploratory and cannot supersede it.

Use “local label/role” and “inter-annotation interval”. `SegmentWhale` is a local annotation label, not a verified individual identity. An interval between marked rows is not proof that the same animal emitted no unmarked clicks. This analysis cannot establish a listener, what a whale heard, a response, or meaning. Seventeen segments are not seventeen encounters: the evidence is one encounter only.

The S05 result therefore qualifies the S01 result but does not settle T03. It supports keeping the short-interval cases available for audio review and obtaining independent encounters with blind acoustic annotation.

## Reproduction

From the repository root, keep the source outside the checkout:

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
curl -fLsS 'https://drive.google.com/uc?export=download&id=15y5Yt0IKtH9wzFNWkyzNdDUnhp-a62Kn' -o "$D/s05-haifa.csv"
echo 'a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7  '"$D/s05-haifa.csv" | sha256sum -c -
python3 -I experiments/closing.py --birth "$D/s05-haifa.csv"
python3 -I experiments/ending_silence_audit_s05.py "$D/s05-haifa.csv" \
  --supplement-sha256 b186685bc3d0eee0c188c21e47a23f57044bf6b973e6759e2e2777db8ddf4625 \
  --json "$D/ending-silence-s05.json"
python3 -I experiments/ending_silence_audit_s05_check.py "$D/s05-haifa.csv"
```

The reproduction commands above verify both source hashes, replay the project W01 scorer on S01 and S05, run both audit scripts and both independent checkers, and write aggregate JSON only. No raw research data is published.
