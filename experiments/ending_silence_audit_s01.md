# T03 · S01 same-label ending-silence audit

**Status:** post-hoc methodological audit; exploratory, not a replication.  
**Owner:** @RenatBogdanov. **PR:** [#222](https://github.com/DenisSergeevitch/whales2human/pull/222).  
**Raw source:** S01 Sharma et al. dialogue table, pinned revision and SHA-256 from [SOURCES.md](../SOURCES.md#s01-dominica-dialogues). Source rows are not redistributed.

## Result in one paragraph

On the seven W01 development dates, the submitted package's own same-day cross-tag shape filter leaves **2,759 rows**. The additional same-tag / different-window filter removes **11** more rows because their inter-click-gap sequences look alike. In the 11 candidate pairs, **none of the absolute annotated intervals overlaps**. Keeping those 11 rows gives 62 scored W01-hit / same-label follow-up pairs. Their median hit-to-within-role baseline ratio is **0.862**. Aggregating first within each recording-window / local-label unit raises the median to **0.965** (9 of 19 units above 1); a date-first, role-window-second bootstrap gives a wide 95% interval of **0.712–1.781**. The result does not support a longer same-label inter-annotation interval after a W01 hit in S01. It does not prove that annotation cuts are wrong or that an animal was silent.

## Row funnel and the frozen-plan count

The [original frozen analysis plan](https://github.com/RenatBogdanov/whales2human/blob/e3759c7a9e43f7a378cf29425aca0d850cd96017/experiments/ending_silence-plan.md#L147-L149) describes **2,381 rows as the total S01 development-date coda count across seven dates**. It does not define 2,381 as the number of codas with a same-label successor. The post-hoc audit therefore compares the plan's stated total with the successive row totals, while keeping the distinct same-label-follow-up counts below.

| Stage | Rows | Difference from frozen-plan total |
| --- | ---: | ---: |
| Rows on the seven W01 development dates with a nonempty local label | 3,030 | +649 |
| After the package's same-day, different-tag, similar-gap filter | 2,759 | +378 |
| After the disputed same-tag, different-window shape filter (sensitivity only) | 2,748 | **+367** |
| Frozen plan's stated seven-date total | **2,381** | — |

The **367** figure is the direct difference between the package's two-filter total (2,748) and the frozen plan's stated total (2,381). The primary package filter alone leaves 2,759 rows, a difference of 378. These are count differences across selection stages, not evidence that the historical plan used either of the package's filters. The original selection worksheet, row list and intermediate manifest are unavailable; the contributor confirmed that 2,381 was a preliminary estimate without a saved selection calculation. Its precise historical derivation therefore remains undocumented.

Separately, applying the audit's same-label-follow-up definition to the first-filter population gives:

| Same-label follow-up condition | Rows |
| --- | ---: |
| At-least-3-click rows after the primary package filter | 2,747 |
| With a following row of the same local label in the same REC | 2,474 |
| Positive / nonpositive same-label intervals | 2,473 / 1 |
| Without a same-label follow-up | 273 |

Subtracting 2,381 from 2,474 gives **93**, but that is only an alternative reading that treats the plan's stated *total* as though it were a same-label-successor eligibility count. The plan does not say that, so 93 is not the primary row-count discrepancy. Under the additional disputed shape filter, 2,465 rows have a same-label successor; the corresponding alternative difference is 84.

An independent reviewer tested whether omitting a date could reproduce the target. Removing both 29 April 2014 tags (sw119a and sw119b) from the primary filter happens to give exactly 2,381 linked codas. This is a post-hoc numerical coincidence, not a recovered selection rule: the frozen plan specifies seven dates, and the original analysis code includes both 29 April tags. A separate enumeration of all 8,192 combinations of date-local tag subsets found that only the full 13-tag selection reproduces 2,748 rows after both shape filters. No evidence justifies dropping 29 April.

The separate duration-field anomaly is also retained: S01 lines 3514 → 3516 sum to −2.3750763 s under the prespecified ICI calculation, while the Duration field implies +4.5749237 s because its fifth gap is 6.95 s. This audit retains the prespecified summed-ICI calculation and documents the mismatch rather than changing definitions.

The 11 extra cross-window shape matches are a sensitivity only. Their absolute annotated intervals do not overlap, so the 11 rows remain in the primary population. Their removal changes the linked-follow-up count from 2,474 to 2,465 but leaves the 62 scored W01-hit pairs and the primary median ratio unchanged.

## W01 replay

After the package's first cross-tag filter, the source table yields:

| Classification | Rows |
| --- | ---: |
| W01-opening eligible rows | 115 |
| No trigger gap at click 9 or later (abstentions) | 41 |
| Triggered rows | 74 |
| W01 hits (at most two more clicks) | **71** |
| Triggered misses (three or more clicks remain) | 3 |

This reproduces **71/74** triggered calls. The three misses remain visible; they are not pooled with hits.

## The 11 disputed cross-window matches

The original extra deletion compares different windows of the same tag by click count and ICI sequence within 2 ms, but does not require the rows to refer to the same event in absolute time. The independent pass finds **11 shape matches and 0 absolute-time interval overlaps**. Their start-time separations range from **254.784 s to 21,642.992 s**. These are similar rhythms in separate portions of a deployment, not duplicate observations under the available timestamps. All 11 rows are retained in the corrected S01 analysis.

The 11 removed rows have click counts 1 (2 rows), 3 (3), 4 (2) and 5 (4). All are ordinary/non-trigger rows; none can be a W01 hit because none has the nine-click opening required by that rule. A direct sensitivity replay with and without this disputed deletion produces the **same 62 scored hit pairs, the same median hit lag (2.775918 s), the same median hit/baseline ratio (0.8623143), and the same three sub-0.6 s hit cases**. One of the 62 baseline ratios changes slightly because one non-trigger control was removed (maximum absolute ratio change **0.0008954**); no hit's own next-row interval changes. Thus the shape-only deletion is invalid preprocessing, but it does not drive the primary S01 median result.

## Same-label inter-annotation intervals

A row is paired only when the same local annotation label has a following row in the same recording window, the preceding interval is positive, and that role-window has at least one positive non-trigger baseline interval.

| Quantity | Recomputed value |
| --- | ---: |
| W01-hit rows | 71 |
| Right-censored / nonpositive hit intervals | 6 |
| Hit intervals with no non-trigger baseline | 3 |
| Scored hit-to-baseline pairs | **62** |
| Median interval after hit | 2.776 s |
| Median hit / within-role baseline ratio, coda-pair weighted | **0.862** |
| Individual pairs above baseline | 19 / 62 |
| Role-window units | 19 |
| Median ratio after role-window aggregation | **0.965** |
| Role-window units above 1 | 9 / 19 |
| Date-first, role-window-second bootstrap 95% interval | **0.712–1.781** |
| Leave-one-date-out role-window median range | **0.927–1.003** |

The date-level units are not uniform. Role-window medians were 0.737 on 16 April 2014 (2 units), 0.903 on 2 March 2015 (8), 1.027 on 19 March 2015 (2), 1.781 on 26 March 2015 (3), and 0.823 on 31 March 2015 (4). The other two development dates had no scored W01-hit pairs. The date bootstrap is descriptive with only seven development dates, five of which contribute hit units; it is not evidence of population-level replication.

A length-matched sensitivity (same window and local label; non-trigger rows within ±2 clicks, or nearest length when none qualify) scored 62 pairs and had median ratio **0.871**, with 24/62 ratios above 1. This does not rescue the predicted longer interval.

## Short intervals and boundary-review candidates

| Threshold | After W01 hits | After non-trigger codas |
| --- | ---: | ---: |
| < 0.3 s | 0 / 62 | 0 / 2,406 |
| < 0.6 s | **3 / 62** | 8 / 2,406 |
| < 1.0 s | 3 / 62 | 34 / 2,406 |

All three hit intervals below 0.6 s should remain visible as audio-review candidates:

| Window / local label | Hit length | Next-row interval |
| --- | ---: | ---: |
| `sw061b002_14375` / `1` | 17 clicks | 0.326 s |
| `sw061b002_14375` / `1` | 18 clicks | 0.392 s |
| `sw078a001_3209` / `2` | 21 clicks | 0.503 s |

The first two are consecutive cases in the same window and label stream, so they are not two independent boundary examples. These counts do not prove an annotation cut; they contradict a categorical claim that there is no short-join candidate after a W01 hit. Audio inspection is still required.

## Consecutive hit transitions

The previous-hit and previous-non-hit groups are now disjoint:

- Next row is another W01 hit after a W01 hit: **40/65**.
- Next row is a W01 hit after a non-hit row: **26/2,419**.

No Fisher exact p-value is reported. Adjacent transitions from the same labelled stream are serially dependent, and the earlier comparison against the full transition pool included the hit-following subset within its own reference group.

## Verdict and limits

The predeclared S01 prediction of a longer same-label post-ending interval is **not supported**: the coda-weighted median ratio is below 1, the role-window median is close to 1, the cluster interval is broad and includes 1, and length matching does not reverse the direction. This is a result about annotation rows on already-used development recordings.

Use “local label/role” and “inter-annotation interval”. `Whale` and `SegmentWhale` are not independently established individual identities. A gap between marked rows is not proof that the animal emitted no unmarked clicks. The result cannot show what another whale heard or did. The S01 dates were already used for W01 and other analyses, so this is not biological replication.

S05 is covered in the separate [S05 audit report](ending_silence_audit_s05.md). That analysis downloaded and SHA-256-verified the pinned Haifa annotation CSV and separately retrieved and hashed the official PMC supplementary workbook. The two files are distinct source objects; the workbook hash is not expected to match the CSV hash. S05 remains limited to one birth encounter, and its `SegmentWhale` labels are reproduced by temporal-overlap segmentation rather than independently verified caller identity. It therefore cannot supply biological replication or settle T03.

## Reproduction

From the repository root, with the original input kept outside the checkout:

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/sperm-whale-dialogues.csv"
python3 -I experiments/ending_silence_audit_s01.py "$D/sperm-whale-dialogues.csv" --json "$D/ending-silence-s01.json"
python3 -I experiments/ending_silence_audit_s01_check.py "$D/sperm-whale-dialogues.csv"
```

The primary script asserts the pinned source hash and principal row-funnel and W01 counts, then computes role-window/date summaries, the nested cluster bootstrap, length-matched sensitivity, short-interval candidates and disjoint next-coda transition counts. The separately written checker parses the raw CSV independently and asserts the key counts. The commands above run both locally and can write aggregate JSON outside the checkout.
