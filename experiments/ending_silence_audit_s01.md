# T03 · S01 same-label ending-silence audit

**Status:** post-hoc methodological audit; exploratory, not a replication.  
**Owner:** @RenatBogdanov. **PR:** [#222](https://github.com/DenisSergeevitch/whales2human/pull/222).  
**Raw source:** S01 Sharma et al. dialogue table, pinned revision and SHA-256 from [SOURCES.md](../SOURCES.md#s01-dominica-dialogues). Source rows are not redistributed.

## Result in one paragraph

On the seven W01 development dates, the submitted package's own same-day cross-tag shape filter leaves **2,759 rows**. The additional same-tag / different-window filter removes **11** more rows because their inter-click-gap sequences look alike. In the 11 candidate pairs, **none of the absolute annotated intervals overlaps**. Keeping those 11 rows gives 62 scored W01-hit / same-label follow-up pairs. Their median hit-to-within-role baseline ratio is **0.862**. Aggregating first within each recording-window / local-label unit raises the median to **0.965** (9 of 19 units above 1); a date-first, role-window-second bootstrap gives a wide 95% interval of **0.712–1.781**. The result does not support a longer same-label inter-annotation interval after a W01 hit in S01. It does not prove that annotation cuts are wrong or that an animal was silent.

## Row funnel and the frozen-plan mismatch

| Stage | Rows |
| --- | ---: |
| Rows on the seven W01 development dates (13 tag views) | 3,030 |
| After the submitted package's same-day, different-tag, similar-gap filter | 2,759 |
| After the additional disputed same-tag, different-window filter | 2,748 |
| Frozen plan's expected count | 2,381 |

The frozen plan's **2,381** sanity count is **367 below** the submitted script's 2,748 result. It cannot be reproduced from the source revision and filters declared in the plan or code. The reproducible funnel is 3,030 → 2,759 → 2,748. The 11-row difference between the last two stages is exactly the disputed extra filter; the remaining 367-row discrepancy is a plan/count inconsistency, not evidence for a new exclusion rule. It should not be silently “fixed” by introducing an undocumented filter.

The initial package filter is labelled here as *the package's cross-tag shape filter*: unlike the launch W01 scorer, the ending-silence loader applies it to all rows in the selected date set, not just W01-eligible long codas.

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

The original extra deletion compares different windows of the same tag by click count and ICI sequence within 2 ms, but does not require the rows to refer to the same event in absolute time. The independent pass finds **11 shape matches and 0 absolute-time interval overlaps**. Their start-time separations range from about 255 s to more than 21,600 s. These are similar rhythms in separate portions of a deployment, not duplicate observations under the available timestamps. All 11 rows are retained in the corrected S01 analysis.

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

S05 is **not included in this report**. Its pinned CSV is linked from the source ledger via Google Drive; I have not retrieved and independently verified that exact file. The result must not be generalized to S05 or to all T03 evidence until that source is checked.

## Reproduction

From the repository root, with the original input kept outside the checkout:

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/sperm-whale-dialogues.csv"
python3 -I experiments/ending_silence_audit_s01.py "$D/sperm-whale-dialogues.csv" --json "$D/ending-silence-s01.json"
python3 -I experiments/ending_silence_audit_s01_check.py "$D/sperm-whale-dialogues.csv"
```

The first script asserts the principal row funnel and W01 counts, computes role-window/date summaries, the nested cluster bootstrap, length-matched sensitivity, short-interval candidates, and disjoint next-coda transition counts. The second script independently parses the raw CSV and asserts the key counts. The GitHub Actions workflow runs both scripts with read-only repository permissions and stores the JSON output as an artifact.
