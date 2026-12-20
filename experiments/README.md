# Reproduce the findings

Run from the root of a clone with **Python 3.11 or newer**. We used Python 3.12.4. Keep source material outside the checkout. The commands below use the original researchers' files or small summaries of our own decisions. The [source ledger](../SOURCES.md) identifies which is which.

## Start with one file

This reproduces the Dominica part of [W01](../discoveries/closing.md) and [F03](../theories/failed/one-click-left.md) from [Sharma et al.](../SOURCES.md#s01-dominica-dialogues). It needs no model, account or third-party Python package.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D/S01"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01/sperm-whale-dialogues.csv"
python3 -I experiments/closing.py --dominica "$D/S01/sperm-whale-dialogues.csv"
```

Expect **115 eligible**, 41 without a forecast, **71/74** correct within two clicks. With close same-date comparisons, the result is 52/54 versus 32.67 expected. The exact one-click forecast gives 34/54 versus 7.83. Compare the [Pacific reversal](../theories/failed/one-click-left.md).

## Other recordings

Keep `D` set as above. Make a folder for each archive you choose. Pass one or more options to [closing.py](closing.py). For the CSV files it checks SHA-256 before reading. Preserve the original bytes and line endings.

| Option | File or directory under `$D` | Expected within two | Matched vs expected |
| --- | --- | ---: | ---: |
| `--pacific` | [S02](../SOURCES.md#s02-pacific-codas) `S02/pacific_coda_data.csv` | 268/285 | 123/129 vs 105.17 |
| `--galapagos` | [S03](../SOURCES.md#s03-galapagos-codas) `S03/codasp.galapagos.20260423.csv` | 10/13 | No matches |
| `--may` | [S04](../SOURCES.md#s04-may-recordings) `S04/` with the worksheets below | 4/4 | 2/2 vs 0 |
| `--birth` | [S05](../SOURCES.md#s05-birth-encounter) `S05/Haifa_annotations.csv` | 79/84 | 72/76 vs 42.17 |

Example after downloading the [main Pacific CSV](https://osf.io/download/9hwmj/?version=2) from the credited archive and placing it in `$D/S02`.

```sh
python3 -I experiments/closing.py --pacific "$D/S02/pacific_coda_data.csv"
```

For the optional May replay, use `xlrd==2.0.2` in a virtual environment. The first worksheet gives click arrival times from column five onward. The 27 files follow the pattern `sw140a_Coda_2.xls`.

- `sw140a` numbers 2, 3, 15, 16
- `sw140b` numbers 7, 8, 11, 12, 13, 14, 25, 27, 28, 30, 31, 33, 36, 38
- `sw143a` numbers 1 through 9

We omit `sw140b` numbers 19, 21 and 26 as overlapping views. The [input checksums](inputs.sha256) are relative to `$D` and cover all 27 spreadsheets, the five source CSVs and the 12 W02 tag files. They identify the launch inputs. The scripts do not fetch or execute source code.

To compare checksums for the files you have, run this from the checkout on macOS or Linux. Change the source prefix to the collection you are checking.

```sh
grep '  S04/' experiments/inputs.sha256 | (cd "$D" && shasum -a 256 -c -)
```

## Which recordings count

The [Dominica dialogue file](../SOURCES.md#s01-dominica-dialogues) has 13 dates. Its development dates are 2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26 and 2015-03-31. The six remaining dates from 2015-04-01 onward have already been scored. [F04](../theories/failed/dive-state.md) preserves the result. They cannot provide another unseen test. Do not select settings on them.

One event can appear on multiple tags. W01 keeps the first view of equal-length Dominica or May sequences whose gaps differ by less than 2 ms on different recorders that day. A study assigning calls to wearers must instead exclude disputed credits. Never count multiple views as independent evidence. The dialogue table is a partial annotation. An empty interval cannot establish silence.

## Dive forecasts

[W02](../discoveries/dive.md) has two levels of reproduction.

```sh
python3 -I experiments/dive.py
```

The [45 derived events](dive-events.csv) have source row locators and three binary decisions. `fast` means the fifth click arrived under half a second from the first. `descending` means prior downward speed reached 0.9 m/s. `away` means at least 20 minutes to the next sustained visit to the top 10 m. This script recomputes **42 sound hits, 43 movement hits and 26.24 expected**. It counts every possible reassignment of fast labels within a tag and compares whole dates separately.

For the original sensor replay, download the 12 processed `prh10.mat` files listed under S06 in [inputs.sha256](inputs.sha256) from [Jacobs et al.](../SOURCES.md#s06-depth-and-posture). Put them in `$D/S06`. Together they occupy about 577 MB. Install NumPy and SciPy in an isolated environment. The example also installs the optional May reader.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy xlrd==2.0.2
.venv/bin/python -I experiments/dive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
.venv/bin/python -I experiments/closing.py --may "$D/S04"
```

We ran the pressure replay with NumPy 2.4.6 and SciPy 1.15.3. It reconstructs the three decisions on all 45 original rows. It replaces the first pressure sample, stops before possible tag release, and requires complete coverage. This run keeps the sample fixed. It cannot test the original caller assignments or independently reselect the excursions. The medians in the report come from the original continuous-time analysis.

## Listener depth

[F05](../theories/failed/fast-listener.md) uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file) and the [S06](../SOURCES.md#s06-depth-and-posture) v2 tag files from [Dive forecasts](#dive-forecasts). Download the listed files manually to the same external `D` directory. The listener script checks SHA-256 against [inputs.sha256](inputs.sha256). It reads eleven of the twelve sensor files. The third-ranked 078b contributes only to the annotation inventory. No manual row selection or audio interpretation is needed to reproduce these calculations.

From the root with those inputs, run the following in a fresh virtual environment. Tested with Python 3.14.8 on macOS.

```sh
python3 -m venv "$D/listener-env"
"$D/listener-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1
"$D/listener-env/bin/python" -I experiments/listener.py "$D" --details
```

[listener.py](listener.py) prints exclusions and, with `--details`, the disposition of each non-focal opening, the two predictions and both error flags at 0.5. Row numbers include the header. `first` and `fifth` indicate the first failed motion check. Positive `delta_m` means deeper. The [plan](listener-plan.md) defines the ridge fits and date split. [Further controls](listener-checks.md) reuse these dates. Expect the following before the date deletion checks for each run.

| Run | Deeper / scored | Brier gain from adding fast |
| --- | ---: | ---: |
| Primary | 2/37 | −.00001585 |
| Allow underway | 14/77 | +.01454037 |
| Alternate view | 2/35 | +.00111044 |
| Alternate allowing underway | 14/73 | +.00050714 |
| Isolated | 1/32 | +.00123607 |
| Isolated allowing underway | 5/58 | +.01338635 |

For a direct spot check, take dialogue rows 420, 904 and 466 on `sw15_061bprh10.mat`. Set `i = floor(10 * (TsTo + ICI1 + ICI2 + ICI3 + ICI4))`. With zero-based indices, subtract the median of pressure samples `i-4` through `i` from the median of `i+196` through `i+200`. Expect **+3.4735, +5.2650 and −4.1724 m**, respectively. A separate local recount using sliding medians, direct timestamp searches and augmented least squares matched all six sets of rows, depth changes and forecasts at printed precision. This is a calculation check on the same data. The command above runs the published analysis only.

## Paired starts

```sh
python3 -I experiments/paired_starts.py
```

[W03](../discoveries/paired-starts.md) uses [19 derived opportunities](paired-starts.csv). The `earlier` and `later` columns refer to source row numbers or local reconstructed May tracks. `lag_ms` is the delay from the earlier to the later start. `margin_ms` subtracts the earlier voice's first gap from that delay. `both_split` records whether both new calls met the split-five definition.

The script rotates outcomes cyclically within each recording, preserving their order. Expect **3/4 versus 0/15**, a mean of 0.98 among the four under rotation, and **3/8** at 300 ms. The rotation replay takes the acoustic analysis as input. A new interpretation of the tracks should preserve the original scoring alongside the proposed change.

## Fourth click

[W04](../discoveries/fourth-click.md) comes with [counts by source and day](fourth-by-day.csv). Each row records the number of sharp and mild openings, the number in each group reaching seven, the matched subset and its reference. The reference is stored in sixths because a case can have one, two or three comparison calls. Divide the sum of `expected_sixths` by six.

```sh
python3 -I experiments/fourth.py
```

The four Caribbean groups give **51/107 versus 34/1,293**, with **48/99 versus 12 expected** after matching. The summary replay does not regenerate the original pairings or the reassignment of clicks hidden by overlap. Use [the selection rules](../discoveries/fourth-click.md) and [sources](../SOURCES.md) to challenge those steps.

## Third click forecast

[T-88](../theories/failed/third-click.md) uses the [S01 file above](#start-with-one-file), checked by SHA-256. Use Python 3.11+ with the standard library. Run from the repository root, with `D` still set as above.

```sh
python3 -I experiments/third_click.py "$D/S01/sperm-whale-dialogues.csv" --cases
```

Expect **509** forecasts on seven dates. Average each date's absolute errors equally. History misses by **22.951 ms** and adjusting for the other voice by **25.502 ms**. The best single weight in hindsight saves **0.144491 ms**. The [plan](third-click-plan.md) fixes the comparison. [Additional checks](third-click-challenge.md) are exploratory.

The final CSV section gives every scored case. `p,a,b` are source row numbers counting the header as 1. Times there are microseconds. Add a quarter of `surprise_us` to `base_us` and compare with `actual_us`. The next two fields show absolute misses. `clear` flags the retrospective collision check. Omit `--cases` for totals only. No manual choices are needed to replay the annotations.

### Third click on four other dates

The [transfer](third-click-transfer-plan.md) needs the same S01 file plus the [27 S04 sheets and S05 CSV](#other-recordings), all outside the clone. Keep [S19A](../SOURCES.md#s19a-retagged-deployment) in the original replay folder `S88A`. This folder name predates the shared source ID adopted in [#37](https://github.com/DenisSergeevitch/whales2human/pull/37). For the optional waveform check, download the 13 FLACs in [this manifest](third-click-audio.sha256) from the [S04 audio folder](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE) into `$D/S04`. Keep the original bytes and filenames.

```sh
mkdir -p "$D/S88A"
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/S88A/$f"
python3 -m venv "$D/third-env"
P="$D/third-env/bin/python"
"$P" -m pip install xlrd==2.0.2 numpy==2.4.6 soundfile==0.13.1
"$P" -I experiments/third_click_transfer.py "$D" --audio --cases
```

Tested with Python 3.12.3. Without `--audio`, only xlrd is required. The inputs are checked against SHA-256. Expect **750** primary cases, **44.706 → 44.148 ms** against **41.873 ms** for repetition, and **29 of 84** waveform passes. The [report](../theories/failed/third-click.md#four-separate-dates) explains why the transfer failed.

With `--cases`, the final table gives the recording, row numbers, timings in microseconds and displaced cue where available. For May, rows refer to sheet one. The last 20 cases (`sw140a`) are the separate alternate view. They never enter the primary score or its rotation. `within` is the weakest within-call waveform correlation and `margin` is P–B similarity minus the larger of P–A and A–B. Blank cells mean no comparison. No manual reassignment of marks is required.

## Ongoing trains

[T-11](../theories/failed/overlap.md) needs the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file), all 27 [S04](../SOURCES.md#s04-may-recordings) sheets and the [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV from [Other recordings](#other-recordings) under the same external `D`. The script checks the launch hashes. With Python 3.11+ run from the root

```sh
python3 -m venv "$D/overlap-env"
"$D/overlap-env/bin/python" -m pip install xlrd==2.0.2
"$D/overlap-env/bin/python" -I experiments/overlap.py "$D" --details
```

[Plan and checks](overlap-plan.md). Expect 38 tagged pairs, 24 complete (12 vs 12 breaks) and 382 birth pairs, 181 complete (120 vs 125). Each `pair` line gives date, recording, recipient row, click number, entrant row, reference row, entrant lead in ms, exposed and reference outcomes, then the earlier check if possible. Rows include the header. One means a break. `end` and `conflict` are unknown. A separate local recount using full timestamp arrays and a direct match search agreed on all 420 pairs and their outcomes. No manual matching required.

## Recipient acceleration

[T-18](../theories/failed/acceleration.md) tests a [fixed increase](acceleration-plan.md)
in the forecast of movement by the whale wearing the tag. Use the
[S01 download above](#start-with-one-file) and seven [Jacobs et al. S06
version 2](../SOURCES.md#s06-depth-and-posture) files. In the archive's
Files list download these individual MATLAB files into `$D/S06`.
See [S18](../SOURCES.md#s18-tag-fields) for the acceleration fields.

```text
sw14_106aprh10.mat  sw14_114bprh10.mat  sw14_119aprh10.mat
sw15_061bprh10.mat  sw15_078aprh10.mat  sw15_085aprh10.mat  sw15_090aprh10.mat
```

From the repository root, with `D` set as above, use a clean Python 3.13
environment. Tested with 3.13.14. The [script](acceleration.py) checks all eight files against
[inputs.sha256](inputs.sha256). No manual event selection is required.

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install numpy==2.4.6 scipy==1.15.3
.venv/bin/python -I experiments/acceleration.py "$D" --events
```

Both comparisons use mean squared log error averaged equally across dates.

- **Fixed +25% adjustment, 64 fast openings.** The adjustment improved 26
  forecasts and worsened 38. Error rose from **0.399618** with prior movement
  and activity to **0.428788** with the adjustment.
- **Fitted effect, all 376 eligible cases.** The sensitivity analysis estimated
  the effect of a fast opening on the training dates and evaluated it on the
  held-out date in each fold. Error was **0.393783** at baseline and
  **0.393778** with the fitted effect.

The rotation upper tail for the fixed rule is **0.5086**. Two further rotations
challenge subsets on the same dates. Omit `--events` to hide the individual
rows. Each row gives the S01 locator (header is row one), fast status, absence
of nearby competing marks, whether all four gaps reach 15 ms, the recent to
earlier activity ratio, observed log activity, three log forecasts and gain.
Negative gain marks a loss. This reconstructs the test given the published
role labels, processed sensors and W02 release cutoffs.

## Two-buoy pace test

[Plan](array-pace-plan.md) · [analysis](array_pace.py) · [result](../theories/current/array-pace.md).
Use [S09](../SOURCES.md#s09-whalesonic). Place the six original HDF5
files named in the [sample manifest](array-pace.sha256) in an external
directory `D`, or use the [optional range reader](array_download.py)
below with curl. It requests selected chunks from ETH, stores about
3.1 GB of decoded arrays outside the checkout and skips existing files.
The analysis validates every slice. Tested on Python 3.14.8.

```sh
python3 -m venv "$D/array-env"
P="$D/array-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 h5py==3.16.0
# Omit both download commands if using complete local HDF5 files.
"$P" -I experiments/array_download.py "$D"
"$P" -I experiments/array_download.py "$D" --transfer
"$P" -I experiments/array_pace.py "$D" --details
"$P" -I experiments/array_pace.py "$D" --transfer --details
"$P" -I experiments/array_pace.py "$D" --reset --details
"$P" -I experiments/array_pace.py "$D" --transfer --reset --details
```

Manifest keys are the recording stem, recorder, start second and length
in seconds. Hash the C-order little-endian float32 sample bytes, channel
order Tetra-A, B, C, Top under `recorders/Rec-*/channels`, 100 kHz,
before filtering and without an array header. Each `trial` line reports
date, minute start in seconds, two local path IDs, latest A, B anchor,
B return, two witness offsets, observed and baseline gaps, A and B
fractional changes, full witness flag and witness return. Times and
gaps after path IDs are sample indices or differences within the minute.
Offsets are witness minus primary, measured at latest A and estimated
from B history. Expect 32 development and 25 transfer cases, transfer
MAE 45.340 → 45.955 ms, rotation tail .691. The optional reset changes
coverage, leaving the same scored cases.

## Source checks across branches

[T-109](source-audit.md) compares two or more local copies of `SOURCES.md` without running contributor code. [Replay the first 99 PR ledgers](source-audit.md#reproduce-the-snapshot) with Python 3.11+ and the [pinned versions](source-heads.tsv). Four proposed IDs have differing titles, and one file hash has nine ID labels.

## Vertical gap

[T-49 evidence](../theories/current/convergence.md) · [plan](convergence-plan.md) ·
[follow-up](convergence-checks.md) · [script](convergence.py)

Keep the [S01 CSV](#start-with-one-file) and the 12 S06 files in
[dive forecasts](#dive-forecasts) outside the checkout. Obtain the latter
manually from [Jacobs et al. v2](../SOURCES.md#s06-depth-and-posture).
The command below adds the [Assayag et al. role table](../SOURCES.md#s19a-retagged-deployment).
The script verifies all inputs. Tested with Python 3.12.16, NumPy 2.3.5
and SciPy 1.17.0.

```sh
D="$HOME/whales2human-inputs"
python3 -m venv "$D/gap-env"
"$D/gap-env/bin/python" -m pip install numpy==2.3.5 scipy==1.17.0
mkdir -p "$D/Assayag"
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/Assayag/roles.csv"
"$D/gap-env/bin/python" -I experiments/convergence.py "$D" --details
```

Expect 263 links in the three supported offset bins, 127 forecasts
(35 fast), 0.670960 m mean absolute error from matched history,
0.647206 m with the fast adjustment and 0.445361 m from linear motion.
Of 140 local shifts, 38 do at least as well. Remove 19 March and
the primary saving changes from +0.023753 to −0.026870 m.
`--details` prints paired S01 rows (header 1), local roles, agreement
with both focal flags, tempo and overlap checks, prior closure,
current gap, observed closure, three forecasts and the saving in metres.
Negative savings are misses. Positive closure means a smaller gap.
It also shows which tag moved on the 15 fast pairs with one focal label.

## Entry and movement

[Plan](entry-motion-plan.md) · [analysis](entry_motion.py) · [results](../theories/current/entry-motion.md).
Keep `D` outside the checkout. Use the [S01 dialogues](#start-with-one-file).
From [S06 v2](../SOURCES.md#s06-depth-and-posture) put eight MAT files
in `$D/S06`. Their names are `sw14_106aprh10.mat` and the corresponding
files for 14_114b, 14_119b, 15_061b, 15_078a, 15_085a, 15_090b and
16_103a. Add the [S19A](../SOURCES.md#s19a-retagged-deployment) CSV.
Every input is SHA-256 checked. Tested on Python 3.14.8.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/motion-env"
"$D/motion-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1
"$D/motion-env/bin/python" -I experiments/entry_motion.py "$D" --details
```

Expect 399 development and 15 transfer cases, savings −.004194
and +.007085, refitted rotation tails .881 and .033. The conditional
transfer tail is 2/10. Each `trial` line gives tag, REC, wearer and
other CSV rows (one-based with header), seconds since other start,
observed log movement, baseline, update and squared-error saving.
Offsets in samples label the earlier-motion and clock controls.

## Vertical array

[Plan](vertical-plan.md) · [detector](vertical.py) · [independent check](vertical_check.py) · [result](../theories/failed/vertical-order.md).
Download the `mergedwav` files from [S06 v2](../SOURCES.md#s06-depth-and-posture)
into an external directory `D` with the [original names](vertical.sha256).
The scripts check SHA-256 before opening audio. File 005 alone suffices
for the short check. All 30 take about 5.15 GB. Tested on Python 3.14.8.

```sh
python3 -m venv "$D/vertical-env"
P="$D/vertical-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/vertical_check.py "$D" --file 5
"$P" -I experiments/vertical.py "$D" --file 5 --details
# Full deployment
"$P" -I experiments/vertical.py "$D" --details
"$P" -I experiments/vertical_check.py "$D"
"$P" -I experiments/vertical.py "$D" --details --without-geometry
```

Expect file 005 span 59.6701 ms at full rate, 59.6667 ms in the
detector. Full run 28 files with channel 2 zero, 2,699 matches, 1,432
geometry vetoes, one series, no pair. Ignoring geometry gives eight
series, still no eligible pair. Peak indices and lag vectors in
`train`, `wide` and `strong` rows are zero-based 72 kHz samples within
file, channels 1, 3, 4, 5 relative to 3. The next entries are signs
for 1, 4 and 5, minimum absolute correlation, largest absolute rival
and span in milliseconds. Use `--file` only for individual checks.
Rotations are informative only with at least two eligible series.

## Pacific arrival test

[Plan](pacific-arrival-plan.md) · [analysis](pacific_arrival.py) · [results](../theories/current/pacific-arrival.md).
Use [S08](../SOURCES.md#s08-hawaiian-array). Set `D` to an empty
directory outside this checkout. The sample uses about 5.2 GiB.
Python 3.14.8, libsndfile 1.2.2. The script checks the FLAC hashes.

```sh
python3 -m venv "$D/pacific-env"
P="$D/pacific-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0
while read -r hash file; do
  curl -fLsS "https://storage.googleapis.com/noaa-pifsc-bioacoustic/${file%%_*}_FLAC/$file" -o "$D/$file" || exit 1
done < experiments/pacific-arrival.sha256
"$P" -I experiments/pacific_arrival.py "$D" --details
"$P" -I experiments/pacific_arrival.py "$D" --transfer --details
"$P" -I experiments/pacific_arrival.py "$D" --extra --details
"$P" -I experiments/pacific_arrival.py "$D" --reverse --details
"$P" -I experiments/pacific_arrival.py "$D" --reverse --transfer --details
```

For manual sample auditing, look up species 46 in Species_Lookup,
match the planned detections in 1705_OdontoceteDetections and
1706_OdontocetesDetections to the respective VisualSightings and
Array sheets in the [workbook](../SOURCES.md#s08-hawaiian-array).
No manual click labels needed. Times in trial rows are 100 kHz ticks
from file start. Columns give file, condition, A and B path IDs,
latest A and B, median gap of B, projected B minus projected A,
last B gap, observed gap, possible masking, then alternative
separation and observed gap at the opposite end of the array.
Expect 72 pairs, four close forecasts at 26.455 ms MAE before and
after shifting, 26/30 wider forecasts scored. Zero pairs on the other
dates or with reversed channels.

## Duration at onset

[PR #151](https://github.com/DenisSergeevitch/whales2human/pull/151)
· [Plan](duration-before-entry-plan.md) · [Results](../theories/failed/duration-before-entry.md).
Set D to an external directory containing the 27 [May worksheets](#other-recordings)
in S04. Fetch [S19A](../SOURCES.md#s19a-retagged-deployment) as below.
The script checks [May](inputs.sha256) and [CSV](paired-opening.sha256)
hashes. From the repository root with Python 3.14.8 run

```sh
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
python3 -m venv "$D/duration-env"
P="$D/duration-env/bin/python"
"$P" -m pip install numpy==2.5.5 xlrd==2.0.2
"$P" -I experiments/duration_before_entry.py "$D" --details
"$P" -I experiments/duration_before_entry.py "$D" --details --transfer
```

Expect 402 of 839 diagnostic pairs with A still ending or continuing
at B's start. For the main forecast expect 554 and 164 starts,
History → Update .05012739 → .04849269 and .04890792 → .04753146.
Detail rows give day, file, P (0 in diagnostic), A, B, B role, B duration,
train mean and full A prediction, then Last, History and Update for
the main cases. Times in seconds, source rows count headers. No manual
matching. A separate decimal-time enumeration with augmented least squares
checked all 1,557 row selections and predictions including diagnostics.

## Overlap without roles

[T-129](../theories/current/role-free.md) · [Plan and checks](role-free-plan.md).
In external D use the [S01](../SOURCES.md#s01-dominica-dialogues) dialogues
and [S05](../SOURCES.md#s05-birth-encounter) Haifa CSV from
[Other recordings](#other-recordings) following [inputs.sha256](inputs.sha256).
Add only the 33 [S62R](../SOURCES.md#s62r-remote-codas) Remote XLS files
from [paired-opening.sha256](paired-opening.sha256). Python 3.14.8.

```sh
python3 -m venv "$D/roles-env"
P="$D/roles-env/bin/python"
"$P" -m pip install numpy==2.5.5 xlrd==2.0.2
"$P" -I experiments/role_free.py "$D" --details
```

Expect 663/374.72542 after the directional screen, 665/653.72198
without labels or screening. The first free track crosses 1.77 in
999/999 draws, keeping original roles where possible in 1/999.
Each pair line gives file, earlier and later rows (including CSV
headers, XLS without header), labels (zero for anonymous), elapsed
seconds and whether retained for the directional comparison. File
lines give group, day or name, file, mark count, span in seconds
and counts of possible copies and close starts. For anonymous data
the directional comparison is unused.

A separate directed-pair enumeration using exact fractions for
the expectations matched all 3,047 pairs across the tables. For a
hand check, two equal one-second marks in a five-second segment have
two chances of 1/5 each. A single observed overlap gives a ratio of
2.5 if assigned different tracks. A separate simulation using sorted
endpoints, occupied-track sets and the same random uniforms matched
the four distributions and threshold counts.

## Bottom pressure test

[Plan](bottom-pressure-plan.md) · [analysis](bottom_pressure.py) · [results](../theories/current/bottom-pressure.md).
Use [S09](../SOURCES.md#s09-whalesonic). Set `D` to an empty directory
outside the checkout. The ten original FLACs use about 3.1 GiB.
Skip the downloads if the files and `channels.yaml` are already
there. The optional [buoy check](bottom_buoys.py) uses public byte
ranges via curl. Omit `--remote` to read the original HDF5 in `D`.
Python 3.14.8, libsndfile 1.2.2. All sample hashes are checked.

```sh
python3 -m venv "$D/bottom-env"
P="$D/bottom-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 h5py==3.16.0
url=https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi/BottomHydrophones
while read -r hash file; do
  curl -fLsS --retry 2 "$url/flac/$file" -o "$D/$file" || exit 1
done < experiments/bottom-pressure.sha256
curl -fLsS "$url/channels.yaml" -o "$D/channels.yaml"
"$P" -I experiments/bottom_pressure.py "$D" --transfer --details --audit
"$P" -I experiments/bottom_pressure.py "$D" --next --details --audit
"$P" -I experiments/bottom_pressure.py "$D" --extra --details --audit
"$P" -I experiments/bottom_buoys.py "$D" --remote --bounds
```

The first command includes development. Expect 27/32 transfer
forecasts verified, 20/26 on the next file and 43/55 on extra
dates. The December 19 gain flips from +.001111 to −.006296
under the alternative pulse check. Zero of four buoys corroborate
the candidate. No manual pulse decisions needed for replay.

Trial lines give day (`next` means December 19 at 22:10), A and B
path IDs, three A and three B arrival times, B period, number of
sensors showing a rise on A, B and earlier A, baseline probability,
status and observed gap (zero for missing). Times and gaps use
50 kHz ticks from file start. The audit prints B reference time,
candidate triplet, shifted sensor offset in ms in the shift field,
timing errors and waveform correlations. On a `supported` line the
shift follows the B reference tick and error is in ticks. Rejected
peaks name the sensor, tick, RMS/background ratio and competing
peak offset. Buoy lookup uses Tetra-A at 100 kHz on each recorder
from 852 to 874 seconds, hashing little-endian float32 bytes.

## Clip boundary check

[T-133](../theories/failed/window-timing.md) asks whether an isolated excerpt's length can give away a marked ending. Use the [S01 file](#start-with-one-file) and [S07 audio](../SOURCES.md#s07-wham-clips). This is a historical archive test. [First plan](window-check-plan.md) · [Length-blind lookup](window-identity-plan.md) · [Later challenges](window-guard-plan.md).

Use a fresh external directory `D` as at the top of this page. The following download gets the 1,501 original WAVs (585 MB) from the pinned public release. Skip the loop if you have those files already. Keep filenames and bytes unchanged.

```sh
mkdir -p "$D/S07"
(
  set -e
  u=https://huggingface.co/datasets/orrp/DSWP/resolve/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be
  i=1
  while [ "$i" -le 1501 ]; do
    curl -fLsS --retry 3 "$u/$i.wav" -o "$D/S07/$i.wav"
    i=$((i+1))
  done
)
uv venv --no-project --python 3.12 "$D/window-env"
P="$D/window-env/bin/python"
uv pip install --python "$P" numpy==2.4.6 scipy==1.15.3
"$P" -I experiments/window_check.py "$D" --cases > "$D/window.txt"
"$P" -I experiments/window_identity.py "$D"
```

Tested with Python 3.12.3 and uv 0.13.9. A Python environment with the same NumPy and SciPy versions also works. Each script verifies S01 and the combined WAV checksum. No network calls or manual labels in the scoring code.

1. In `window.txt`, expect 599 shared pairs and 118/880 primary end hits against 363/31,680 displaced positions. The score is the difference in percentage points. Each shifted position competes against all 36 others, including the original prediction. The W03 search gives 12 decoy matches across three overlap groups and no true pattern. `--cases` adds two CSV sections. The first gives identical runs in zero-based PCM frames. The second gives every channel's component and winning offset in milliseconds, 0 for a central hit, `none` for no qualifying peak and `abstain` for incomplete coverage.
2. The second command rebuilds the 120 kHz components and matches one-second excerpts. It prints both channel counts, links missing exactly one mark, and every concordant row including misses. Expect 398 reference patterns, 13 links and **10/12** duration hits vs **0/132** displaced. The alternative gap reading gives 9/10. The sensitivity table gives signed error in samples, competing headers and flags for unseen endpoints and reverse matches.

The first run stopped at CSV export because of a missing import. Fixing the import left all scores and 599 overlap rows unchanged. Separate implementations checked all 2,634 channel rows, the duplicate grouping and the timing links. The independent grid check initially verified only three pairs because of an implementation error. After correction, it agreed with the peak search on all 599. A separate search using direct window sums and offset intersections reproduced all W03 detections.

## Missing coda

[T-114](../theories/failed/masked.md) · @weals-theater with OpenAI Codex · [#114](https://github.com/DenisSergeevitch/whales2human/pull/114) · [Plan](masked-plan.md)

In the external directory `D`, place the [S01 dialogue CSV](#start-with-one-file),
[all 27 S04 worksheets and the S05 Haifa CSV](#other-recordings) and the
[S19A retagged CSV](../SOURCES.md#s19a-retagged-deployment) as `Assayag/roles.csv`.
Keep the original bytes. The [script](masked.py) checks the
[launch hashes](inputs.sha256) and the retagged file's hash.

Run from the repository root in a Python 3.12 virtual environment.

```sh
python3 -m pip install numpy==2.3.5 xlrd==2.0.1
python3 -I experiments/masked.py "$D" --transfer --details > "$D/masked.txt"
python3 -I experiments/masked_check.py "$D" "$D/independent.jsonl" --transfer --check "$D/masked.txt"
python3 -I experiments/masked_audit.py "$D"
```

Expect 326 development and 63 transfer windows. The 2023 birth recording
adds 1,419 masks from one encounter. The [independent replay](masked_check.py)
checks 1,808 trains to within 1e-8. [Additional checks](masked_audit.py)
enumerate rotation combinations and report count and rapid-train controls.
Compare the date-averaged
edit loss with and without the other voice's rhythms. A positive difference
(base minus augmented) favors adding those rhythms. The detailed output
keeps individual reconstructions and source rows outside the checkout.
Each JSON line begins with `{`. Times are elapsed seconds after the first
click, which is omitted. The four flank IDs give previous B, next B,
previous A and next A in that order. See [the extra comparison](masked-checks.md).

## Later repertoire

[Plan](later-repertoire-plan.md) · [analysis](later_repertoire.py) · [results](../theories/failed/later-repertoire.md).
Set D to an empty directory outside this checkout. Python 3.14.8
and curl. The script checks the hashes of [S01](../SOURCES.md#s01-dominica-dialogues)
and [S82R](../SOURCES.md#s82r-recording-identifiers).

```sh
mkdir -p "$D/S01"
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install openpyxl==3.1.5
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/S01/DominicaCodas.csv"
curl -fsSL --retry 2 https://raw.githubusercontent.com/Project-CETI/Database-for-ship-noise/3c0fe9dc49c08c315995ae92e4de9045e07f2b82/Results.xlsx -o "$D/Results.xlsx"
"$D/env/bin/python" -I experiments/later_repertoire.py "$D" --details
```

Expect 80 issued, 18 without later observations. Savings .00417042
on 21 early targets and −.00390470 on 41 later ones. Rotation tails
.006 and .924. Details give unit, recipient, both dates, counts,
target fraction, five forecasts, saving, companion counts and number
of unknown calls in shared recordings. No manual matching.

## Close lead

[Plan](close-lead-plan.md) · [analysis](close_lead.py) · [result](../theories/current/close-lead.md).
Use [S09](../SOURCES.md#s09-whalesonic) and [S87M](../SOURCES.md#s87m-norway-annotations).
Set D to an empty external directory. Allow about 4 GB of space.
Tested with Python 3.14.8, curl and libsndfile 1.2.2. The
[reader](lead_download.py) fetches public ranges. Add `--local`
to its two calls to use full original HDF5 files already in D.

```sh
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 h5py==3.16.0
url=https://zenodo.org/api/records/24194869/files
for f in 2023-12-19--22-10-13--fully_annotated_clip.wav annotated_no_orca_clicks.csv annotated_with_orca_clicks.csv; do
  curl -fsSL --retry 2 "$url/$f/content" -o "$D/$f" || exit 1
done
"$P" -I experiments/lead_download.py "$D"
"$P" -I experiments/close_lead.py "$D" --details
"$P" -I experiments/lead_download.py "$D" --transfer
"$P" -I experiments/close_lead.py "$D" --transfer --details
"$P" -I experiments/lead_local.py "$D"
```

[Checksums](close-lead.sha256) for WAV and CSV use file bytes.
For NPY use the decoded little-endian float32 sample bytes,
no header. IDs 0–9 follow FILES in the reader, then the buoy letter.
IDs 2 and 4 lack a primary channel and are skipped. Local checks
use A, B, C, Top in that order on each of three buoys.

Expect zero residual ticks on the 28 alignment checks. Trial lines
give path A and B reference ticks, signed leads on buoys B, C, D,
median and observed interval (zero for missing), all in 10 µs
ticks relative to excerpt start. Error order follows the results
table. Expect 12 manual-supported forecasts, 15 automated, one
later, zero primary transfer and three additional. The nine
extra channels in the [local check](lead_local.py) give no buoy
passing all criteria. No manual matching.

## Shared foraging

[Plan](shared-foraging-plan.md) · [analysis](shared_foraging.py) · [results](../theories/failed/shared-foraging.md).
Use [S23](../SOURCES.md#s23-norway-sonar-states) and [S95T](../SOURCES.md#s95t-norway-deployment-clocks).
Use an empty external directory D, Python 3.14.8 and curl.
Table 1 clock values are in the script. No manual matching.

```sh
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
file=spermwhale_sonar_state_series.csv
curl -fsSL --retry 2 "https://zenodo.org/api/records/5014421/files/$file/content" -o "$D/$file"
"$P" -I experiments/shared_foraging.py "$D/$file" --details
```

Expect 7,182 training rows and 654, 652 and 658 target minutes.
Brier .06676689 to .06695817, shift tail .864. The ten-minute
alternative saves .00017082 and the joint upper tail is .194.
Each minute line prints tag, target and two donor window starts
in seconds since midnight July 18 UTC, cue, outcome and the six
probabilities in the order of the forecast table. Donors are
alphabetical excluding the recipient. All source hashes checked
by the script for the input CSV.

## Coda and first-click clocks

[T-126](../theories/current/coda-sonar.md) · [Plan and checks](coda-sonar-plan.md).
In external D put the 12 [Haifa](../SOURCES.md#s62r-remote-codas) WAV and
XLS pairs under Remote, as in [coda-sonar.sha256](coda-sonar.sha256).
Use the original files without spreadsheet conversion. Add the
[IPI workbook](../SOURCES.md#s120-dominica-pulse-intervals) at the root of D.
Tested under Python 3.14.8 and libsndfile 1.2.2.

```sh
curl -fLsS https://raw.githubusercontent.com/Project-CETI/Predicting-Mesoscale-Movements-of-Sperm-Whale-Units-in-the-Caribbean-Through-Social-Dynamics/547f93d41a4d0c8fc4fa2dc1bd36a9dd1d3aef0c/IPI_dataset.xlsx -o "$D/IPI_dataset.xlsx"
python3 -m venv "$D/sonar-env"
P="$D/sonar-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 openpyxl==3.1.5 xlrd==2.0.2
"$P" -I experiments/coda_sonar.py "$D" --split dev --details --diagnostic
"$P" -I experiments/coda_sonar.py "$D" --split reserve --details --diagnostic
```

Expect 0 and 165 raw forecasts, none with verified clocks. Only
CETI23-225 passes the separate crop check (20 s, 86/92 odd wins,
56 shared peaks). Each case gives March day, name, IPI sheet, three
IPI rows, recent and older coda rows (zero absent), next gap in ms,
outcome, probabilities, no shared marks, stable phase IPI and clock
flags. Match lines give file, sheet, IPI row, coda row and click,
absolute difference in ms, equality and both sample indices. Reuse
lines for the 20 s diagnostic give IPI row, coda row and click,
excerpt time, signed difference in ms, both filtered and both raw
sample indices. Rows include any header, samples start at zero.

A separate calculation read PCM with the standard wave module,
bounded coverage by exhaustive windows, evaluated the 165 triples
with exact fractions and checked all 164 rotations. A direct-form
filter with explicit sample windows matched the odd and even counts
on 225 at 0 and 20 s and all 56 pairs of raw and filtered peaks.
No manual selection or audio export.

## Azores turns

[T-117](../theories/failed/azores-turn.md) · [Plan](azores-turn-plan.md).
Put [S01](../SOURCES.md#s01-dominica-dialogues) dialogues and all 27
[S04](../SOURCES.md#s04-may-recordings) first sheets from
[Other recordings](#other-recordings) under external D following
[inputs.sha256](inputs.sha256). Add [S19A](../SOURCES.md#s19a-retagged-deployment)
and [S117A](../SOURCES.md#s117a-azores-audit) as below. Tested with
Python 3.14.8. The last two commands add the optional soundtrack
check (1.10 GB). All hashes are checked on read.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
curl -fLsS 'https://osf.io/download/y3htf/?version=1' -o "$D/Aco_audit_case1.csv"
python3 -m venv "$D/turn-env"
"$D/turn-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 av==19.1.0 xlrd==2.0.2
"$D/turn-env/bin/python" -I experiments/azores_turn.py "$D" --details
curl -fLsS 'https://osf.io/download/fvwcd/?version=1' -o "$D/Case1.mp4"
"$D/turn-env/bin/python" -I experiments/azores_turn.py "$D" --audio
```

Expect 1,582 and 21 forecasts with savings −.0183766 and −.0325946.
Each case gives day, file, anchor and next row including header, seconds
apart, roles (1 = focal), history rows, four probabilities in report
order and saving. The first soundtrack pass stopped because 62 one-tick
steps break exact continuity at 44.1 kHz. Filter the decoded signal
continuously and bin peaks by frame presentation times without padding.
Expect .656, .607, .828 in offset order 0, −1, +1 seconds. A separate
backward search and exact fractions reproduced every selection, role
and probability within .000000051. A whole-signal direct-form filter,
separate window selection and rank statistic matched all three results.

## Early entry

[T-108](../theories/failed/early-entry.md) · [Plan and checks](early-entry-plan.md).
Put the [S01](../SOURCES.md#s01-dominica-dialogues) dialogues,
[S05](../SOURCES.md#s05-birth-encounter) Haifa annotations and
[S04](../SOURCES.md#s04-may-recordings) first sheets from
[Other recordings](#other-recordings) under external D following
[inputs.sha256](inputs.sha256). Place the matching mono FLACs in
`D/S04` using [these stems](early-audio.sha256). Only sw140b_Coda_11
and sw143a_Coda_4 are opened. Add the [S19A](../SOURCES.md#s19a-retagged-deployment)
file below. Tested with Python 3.14.8.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/dswp-2014-2016-retagged-maor-2025.csv"
python3 -m venv "$D/early-env"
"$D/early-env/bin/python" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
"$D/early-env/bin/python" -I experiments/early_entry.py "$D" --details
```

Expect 433 development and 108 transfer rows, Brier savings −.0009315
and +.0004855. A case line gives date, recording, anchor, next start,
last qualifying entrant (row numbers include the header), outcome,
history and updated probabilities, both with phase, older placebo
probability and saving. Audio lines give A and B rows, outcome, gain,
within and across similarities. No manual peak choices. A separate
scan with explicit triples and Newton updates reproduced the row
sets and all five probabilities to .0000002 on 2,513 cases including
both birth versions. The first independent parser assumed a gap on
every row and stopped at a singleton. Retaining that onset agreed
with the primary code. Independent sample-by-sample peak searches
and dot products reproduced the four similarity values.

## Next opening

[PR #5](https://github.com/DenisSergeevitch/whales2human/pull/5) uses the [S01](../SOURCES.md#s01-dominica-dialogues) dialogue CSV from [Start with one file](#start-with-one-file) and all 27 [S04](../SOURCES.md#s04-may-recordings) worksheets from [Other recordings](#other-recordings) under the external directory `D`. The script verifies their hashes. No audio or manual reassignment is needed. From the root with Python 3.11+ run

```sh
python3 -m venv "$D/gap-env"
"$D/gap-env/bin/python" -m pip install xlrd==2.0.2
"$D/gap-env/bin/python" -I experiments/next_gap.py "$D" --details
```

[Expected scores](../theories/failed/latest-gap.md) after the source audit are 213 returns at 46.4600 and 34.9210 ms (216 alternate). The script first prints 47 candidate links with 90 flagged rows across tags, then both original runs, both audited runs and the two unchanged May runs. Original scores are 215 returns with context and updated errors of 44.3280 and 32.8560 ms, then 61 May returns at 37.1698 and 44.6194 ms. Details include row numbers (header = 1), unscored issues, time from A2 to B1 and all errors. The [plan](next-gap-plan.md) includes the secondary checks. Only the first eligible cue after the previous wearer start counts, even when the five seconds elapse unscored. A separate recount by grouping on the next wearer start and computing errors directly from the five locators agreed across the four runs.

## Spectral entry test

[Plan](spectral-entry-plan.md) · [analysis](spectral_entry.py) · [results](../theories/current/spectral-entry.md).
Set `D` outside the checkout. Put eight [S06 v2](../SOURCES.md#s06-depth-and-posture)
sensor files under `$D/S06`. Use `sw14_106aprh10.mat` and corresponding
files for 14_114b, 14_119b, 15_061b, 15_078a, 15_085a, 15_090a and
16_103a. Download the [S19A](../SOURCES.md#s19a-retagged-deployment)
and [S58B](../SOURCES.md#s58b-spectral-labels) tables as follows.
All inputs are SHA-256 checked. Tested on Python 3.14.8.

## Sustained order

[T02 · lead runs](lead-runs/README.md) tests the next two pairs after
a switch, revisits the earlier entry forecast and audits source assignments
on two receivers and in audio. [Verdict and limitations](../theories/failed/sustained-lead.md).

## Paired opening test

[Plan](paired-opening-plan.md) · [analysis](paired_opening.py) · [results](../theories/current/paired-opening.md).
Use an external directory `D` with [S01](#start-with-one-file) and
the 27 [S04](#other-recordings) sheets above. Put the [S19A](../SOURCES.md#s19a-retagged-deployment)
file directly in `D`. For the second run add [S05](#other-recordings)
and copy the 33 paired [S62R](../SOURCES.md#s62r-remote-codas) original
WAV and XLS files to `$D/Remote`. Use the source files without spreadsheet
conversion or renaming. See the [additional checksums](paired-opening.sha256).
Tested with Python 3.14.8 and libsndfile 1.2.2.

```sh
f=dswp-2014-2016-retagged-maor-2025.csv
curl -fLsS "https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/$f" -o "$D/$f"
for f in codamd.csv codasp.csv; do
  curl -fLsS "https://raw.githubusercontent.com/Project-CETI/coda-vowel-phonology/be751b8761c87813754dba10ad7068a9e71367c0/$f" -o "$D/$f"
done
python3 -m venv "$D/spectrum-env"
P="$D/spectrum-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1
"$P" -I experiments/spectral_entry.py "$D" --details
```

Expect 464 manual forecasts, development savings −.000420, transfer
unavailable. Automatic selection gives 407 plus seven, savings −.000939
and +.001589. Each trial line reports tag, recording, S19A rows
(count the header), manual and automatic categories, type, seconds
from anchor end to next start, observed switch, baseline and updated
probabilities and Brier saving.

python3 -m venv "$D/paired-env"
P="$D/paired-env/bin/python"
"$P" -m pip install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 xlrd==2.0.2
"$P" -I experiments/paired_opening.py "$D" --details
"$P" -I experiments/paired_opening.py "$D" --anonymous --details
```

Expect 174 development and 75 transfer pairs, savings −.004097 and
+.000627. The second run gives 23 and 213 remote pairs with two and
34 waveform passes respectively, and 2,203 birth pairs. Trial rows
give day, recording, A and B rows (one-based including any header),
roles (1 wearer, 0 pooled others, −1 unknown), lag, A and B gaps
in seconds, baseline and updated quick probabilities, and Brier
saving. Audio rows give recording, row pair, minimum within-series
and maximum between-series correlations. Remote sheets have no header.

## Buzz peaks and pitch

[T-119](../theories/failed/buzz-peaks.md) · [Plan and correction](buzz-peaks-plan.md)
· [Clock check](buzz_clock_check.py) · [Forecast](buzz_peaks.py).
Use [S101B](../SOURCES.md#s101b-buzz-tables) Data Sheet 1 for the model.
Only the clock check needs [S148M](../SOURCES.md#s148m-norwegian-minute-records)
and the packages beyond NumPy. Both scripts check input hashes.
Tested on macOS with Python 3.14.7. Run from the repository root.

```sh
D="$(mktemp -d)"
curl -fsSL --retry 2 'https://public-pages-files-2025.frontiersin.org/articles/417124/file/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1' -o "$D/buzz.zip"
curl -fsSL --retry 2 'https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd' -o "$D/Manuscript_mtab_etab.Rd"
python3 -m venv "$D/env"
P="$D/env/bin/python"
"$P" -m pip install numpy==2.5.5 rdata==1.1.0 pandas==3.1.2 xarray==2026.12.0
"$P" -I experiments/buzz_clock_check.py "$D/buzz.zip" "$D/Manuscript_mtab_etab.Rd"
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --test --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --compare-clocks --details
"$P" -I experiments/buzz_peaks.py "$D/buzz.zip" --test --details --attachment
```

The clock check recovers one origin per tag by subtracting elapsed
seconds from UTC in every minute row. Compare its `offset_s` with
`CORRECTION` in the scorer. Expect −7200, −7200, −7200, −282, 0, 0, +5
in printed tag order. Each of the last two columns sums the smaller
of the two counts of starts per minute, divided by the number of
covered buzz starts for that clock. Count only bins with known
`nBUZZ`, including their left edge and excluding their right edge.
For 186b expect 278/278 with the correction and 264/278 without it.

The first forecast command uses only 2005 (294 cases, peak slope
−.00179401). The second includes the two previously scored 2017
dates. Expect 202 test cases, context .01638285, peaks .01635811,
101 closer and 101 worse, rotation tail .316. The hindsight bounds
are 2.273664% and 0.000469%. The post hoc adjacency check has
37 cases, 23 closer and rotation tail .400.

Each `case` line gives clock shift in seconds (0 for primary), table
IDs for B, previous B and A, seconds since A ended, observed square
root of pitch variance, four forecasts and the last two squared errors.
`skip` gives the first failed check for a B row. Hours past 23 continue
from deployment midnight. For `case 0 sw17_182b_84` expect previous B
`sw17_182b_83`, A `sw17_182a_78`, 89.5 s and .07189672 vs .07190250.

`--compare-clocks` runs both selections. Each `donor` row gives the
shift, B, status, old and new A, and both ages on corrected clocks.
At shift zero expect 150 unchanged, 39 changed, 20 lost and 13 added
on test dates. The last command reproduces the [superseded run](https://github.com/ildarshidullin-png/whales2human/blob/8887e3012578096a57d7defc939191bed4618267/theories/failed/buzz-peaks.md)
(209 test cases, .01693465 vs .01694876, rotation tail .954).
Omit `--details` for summaries.

A separate Codex reconstruction used integer microseconds, SQL joins
and augmented least squares. All 496 corrected primary triples matched.
Outcomes and four forecasts agreed within 10⁻¹² at printed precision.
The attachment replay matched the original detailed output byte for
byte. These checks use the same recordings. The commands above run
the published analysis.

## Contributions

When reporting a discrepancy, give the source release, command, environment, observed value and comparison. Include the failing case in your PR. Preserve the public launch result when proposing a correction and link the two records in [LOG.md](../LOG.md).

## Opening gap change

Use the unchanged S01 file from [Start with one file](#start-with-one-file).

```sh
python3 -I experiments/gap_change.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect 56 and 15 triples, then 42 and 13 with a 200 ms buffer.
[Report and controls](../theories/failed/gap-change.md) | [Frozen plan](gap-change.md)

For the separate five-date check use the same file.

```sh
python3 -I experiments/gap_change.py "$D/S01/sperm-whale-dialogues.csv" --multi
```

Expect no scorable dates under the two-wearer requirement. Excluding
all cross-tag matches leaves 24 triples (20 with the buffer). Equal-date
errors for repeat and halfway are 13.745 and 18.344 ms before the buffer.

## Hawaii pace

[Plan](hawaii-pace-plan.md) and [report](../theories/current/hawaii-pace.md).
Use Python 3.11+ (tested 3.14.7), NumPy 2.4.6 and SoundFile 0.14.0
(libsndfile 1.2.2). In Bash, with these dependencies installed, download
the six [NOAA S08](../SOURCES.md#s08-hawaiian-array) files outside the clone.

```bash
D="$HOME/whales2human-inputs/S08"
mkdir -p "$D"
while read -r digest file; do
  curl -fLsS "https://storage.googleapis.com/noaa-pifsc-bioacoustic/${file%%_*}_FLAC/$file" -o "$D/$file" || exit 1
done < experiments/hawaii-pace.sha256
python3 experiments/hawaii_pace.py "$D"
```

The script checks SHA-256, prints the full-rate counterexample audit,
then every forecast and all minute summaries. Each case gives three A
times, three B times and the target in 10 microsecond ticks from file
start, direction order, delay vectors and absolute errors in ms (B mean,
toward A, last B, rotated). Expect 1,264 October cases and 356 buffered,
zero in July. No manual labeling. To check metadata separately, use the
UTC intervals and sheets listed in S08.

## Buzz and depth

[Plan](buzz-depth-plan.md) · [Report](../theories/failed/buzz-depth.md) ·
[S23](../SOURCES.md#s23-norway-sonar-states) · [S95T](../SOURCES.md#s95t-norway-deployment-clocks).
Python standard library only. No manual assignments.

```sh
D="$HOME/whales2human-inputs/S23"
mkdir -p "$D"
curl -fLsS https://zenodo.org/records/5014421/files/spermwhale_sonar_state_series.csv -o "$D/spermwhale_sonar_state_series.csv"
python3 -I experiments/buzz_depth.py "$D/spermwhale_sonar_state_series.csv"
```

Expect 211 informative minutes with mean absolute errors of 40.5349 m
(shared) and 43.3892 m (cue). Cases print all single positives, including
low contrast. CSV row numbers count the header. Positive index 0 or 1
selects the other tags in alphabetical order. Hour 24 is midnight on the Table 1 scale.
Shifts are seconds added to the other clocks. Contrast and errors are in
metres. Positive gain favors the buzz adjustment.

For the [hour check](../theories/failed/buzz-depth.md#hour-labels), append --minus-two-hours
to the buzz_depth.py command. Only hour labels should change.

## T03 same-role ending-silence audit

This is a post-hoc methodological audit, not a new preregistered biological test. See the [audit plan](ending_silence_audit_plan.md), [S01 report](ending_silence_audit_s01.md), [draft PR #222](https://github.com/DenisSergeevitch/whales2human/pull/222), and upstream [issue #173](https://github.com/DenisSergeevitch/whales2human/issues/173).

The S01-only primary parser checks the pinned public CSV SHA-256, applies the submitted package's first cross-tag preprocessing step, retains the 11 additional same-tag / different-window shape matches, and reports the row funnel, date-level and role-window lag summaries, nested cluster bootstrap, length-matched sensitivity, short-interval candidates and disjoint transition counts. The second parser is independently written from the raw CSV and asserts the main row counts and candidates.

```sh
D="$HOME/whales2human-inputs"
mkdir -p "$D"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/sperm-whale-dialogues.csv"
python3 -I experiments/ending_silence_audit_s01.py "$D/sperm-whale-dialogues.csv" --json "$D/ending-silence-s01.json"
python3 -I experiments/ending_silence_audit_s01_check.py "$D/sperm-whale-dialogues.csv"
```

The pinned S01 workflow first replays the original project W01 scorer, then runs the new analysis and independently written count checker. The first audit workflow [completed successfully](https://github.com/RenatBogdanov/whales2human/actions/runs/50663726994); its checker printed **PASS** and its [JSON artifact is available here](https://github.com/RenatBogdanov/whales2human/actions/runs/50663726994/artifacts/17380907427). A new run against the current upstream base is triggered by this merge. S01 result: 71/74 W01 triggered calls replayed; 62 same-label hit pairs scored; hit/baseline median ratio 0.862 (role-window median 0.965; date-first bootstrap 95% interval 0.712–1.781). This is an annotation-row result, not evidence of animal identity or biological silence. S05 remains pending independent retrieval and verification.
