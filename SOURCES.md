# Sources and researcher credits

This is the ledger for the work published here. The original researchers collected or released the data. The predictions, selection rules, comparisons and mistakes in this repository belong to the reanalysis. A source credit implies no endorsement.

**Every PR updates the [use log](#use-log)**, including replications, negative findings, corrections and documentation changes. Cite the source IDs in the experiment log and link to individual entries in the report. When citing a result elsewhere, cite the original data team and paper alongside the relevant version of this project.

## Use log

| Date | Owner and PR | Work | Sources and use |
| --- | --- | --- | --- |
| 2026-12-20 | @RenatBogdanov · [PR #222](https://github.com/DenisSergeevitch/whales2human/pull/222) | [T03 audit](experiments/ending_silence_audit_s01.md) | [S01](#s01-dominica-dialogues) · Pinned public dialogue table for an independent annotation-row preprocessing audit. S05 was not accessed. No source data redistributed. |
| 2026-12-20 | @DenisSergeevitch · launch | [W01](discoveries/closing.md), [F03](theories/failed/one-click-left.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter) · Inter-click intervals for the ending rules |
| 2026-12-20 | @DenisSergeevitch · launch | [W02](discoveries/dive.md), [F02](theories/failed/descent-command.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Roles, onset times, depth and pitch |
| 2026-12-20 | @DenisSergeevitch · launch | [F04](theories/failed/dive-state.md) | [S01](#s01-dominica-dialogues), [S06](#s06-depth-and-posture) · Archived development and holdout comparison of coda type with dive state |
| 2026-12-20 | @DenisSergeevitch · launch | [W03](discoveries/paired-starts.md) | [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings) · Paired starts, May audio reassignment |
| 2026-12-20 | @DenisSergeevitch · launch | [W04](discoveries/fourth-click.md) | [S01](#s01-dominica-dialogues)–[S05](#s05-birth-encounter), [S07](#s07-wham-clips) · Openings, lengths and an overlapping call correction |
| 2026-12-20 | @DenisSergeevitch · launch | [F01](theories/failed/rapid-invitation.md) | [S08](#s08-hawaiian-array), [S09](#s09-whalesonic), [S10](#s10-crow-study) · Field audio and methodological inspiration |
| 2026-12-20 | @DenisSergeevitch · launch | [Current theories](theories/current/) and [README](README.md) | S01–S10 as linked above, [S11](#s11-cover) for artwork |
| 2026-12-20 | @DenisSergeevitch · direct maintainer update | [Agent instructions and cover](LOG.md#contributions) | [S11](#s11-cover) · Restored the illustration for high-density displays. [S12](#s12-autoresearch) · Adapted the research loop for agents. No new whale data. |
| 2026-12-20 | @vezmenov · [PR #1](https://github.com/DenisSergeevitch/whales2human/pull/1) | [T01 / F05](theories/failed/fast-listener.md) | Reuse [S01](#s01-dominica-dialogues) dialogue roles, starts and click gaps with [S06](#s06-depth-and-posture) v2 pressure and pitch from the [W02 inputs](experiments/README.md#dive-forecasts). [Listener replay](experiments/README.md#listener-depth) selects one tag per development date, forecasts 20 s depth changes and checks alternate tags, movement and interleaving. No new data. |
| 2026-12-20 | @vezmenov · [PR #11](https://github.com/DenisSergeevitch/whales2human/pull/11) | [T-11](theories/failed/overlap.md) | Reuse [S01](#s01-dominica-dialogues) dialogues and [S04](#s04-may-recordings) worksheets from [W03](discoveries/paired-starts.md) sources for within-call timing and role assignments. Use [S05](#s05-birth-encounter) Haifa annotations from [W01](discoveries/closing.md) for a separate segment-local overlap comparison. No new data. |
| 2026-12-20 | @GusevV1987 · [#88](https://github.com/DenisSergeevitch/whales2human/pull/88) | [T-88](theories/failed/third-click.md) | Reused [S01 dialogues](#s01-dominica-dialogues) from W03. Selected one tag per development date, built local-role triples from annotated starts and gaps, compared third-click errors, shifted cues and bounded possible gains. Tested the fixed S01 forecasts on [S19A](#s19a-retagged-deployment) sw103a (Whale labels, starts and gaps only), [S04](#s04-may-recordings) May sheets and [S05](#s05-birth-encounter) Haifa annotations. Compared short waveform windows in [13 S04 recordings](experiments/third-click-audio.sha256). No original files redistributed. |
| 2026-12-20 | @vezmenov · [#29](https://github.com/DenisSergeevitch/whales2human/pull/29) | [T02](theories/current/array-pace.md) | Reuse the [S09](#s09-whalesonic) archive from F01. Select six dates, extract four-channel pulses on two buoys, match by delays and forecast gaps. |
| 2026-12-20 | @GusevV1987 · [#109](https://github.com/DenisSergeevitch/whales2human/pull/109) | [T-109](experiments/source-audit.md) | Compared titles and hash references in [S109P](#s109p-source-ledgers). Checked two revisions of the [same S19A file credited in #37](#s19a-retagged-deployment) for byte equality only. |
| 2026-12-20 | @vezmenov · [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) | [T-37](theories/current/entry-motion.md) | Reuse [S01](#s01-dominica-dialogues) and [S06](#s06-depth-and-posture) from W02. Add 10 Hz acceleration differences and the sw103a motion file. Match [S19A](#s19a-retagged-deployment) sw103a starts from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19) to the same deployment. |
| 2026-12-20 | @vezmenov · [#43](https://github.com/DenisSergeevitch/whales2human/pull/43) | [W03](theories/failed/vertical-order.md) | Use [S06](#s06-depth-and-posture) v2 deployment 1 WAVs for a separate April 2018 timing check. Compute cross-channel delays, physical bounds and train assignments. |
| 2026-12-20 | @vezmenov · [#55](https://github.com/DenisSergeevitch/whales2human/pull/55) | [T02](theories/current/pacific-arrival.md) | Reuse [S08](#s08-hawaiian-array) from F01 on nine other dates. Match the survey workbook to 29 one-minute files, assign paths by delay and forecast acoustic arrivals. |
| 2026-12-20 | @weals-theater · [#49](https://github.com/DenisSergeevitch/whales2human/pull/49) | [T-49](theories/current/convergence.md) | Reuse [S01](#s01-dominica-dialogues) and [S06](#s06-depth-and-posture) from [W02](discoveries/dive.md) for cross-tag openings, annotated activity, pressure, pitch and vertical separation. Reuse [S19A](#s19a-retagged-deployment) from [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) on sw119a, sw119b, sw078a, sw078c, sw090a and sw090b. Check both focal flags by tag, onset and four gaps at S01 precision. Of 254 views, 250 agree and four have no match. The primary comparison is undirected. |
| 2026-12-20 | @weals-theater with OpenAI Codex · [#114](https://github.com/DenisSergeevitch/whales2human/pull/114) | [T-114](theories/failed/masked.md) | Reuse [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings) and [S05](#s05-birth-encounter) from [T-11](theories/failed/overlap.md) for onsets, local roles and click intervals around masked codas. [S19A](#s19a-retagged-deployment) from [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) supplies sw103a on 12 April 2016 and now also checks S01 roles on the seven development dates using tag, onset and the first two intervals. No precomputed histories. Use the assignment checks in [#92](https://github.com/DenisSergeevitch/whales2human/pull/92), including disputed May sheets from [#48](https://github.com/DenisSergeevitch/whales2human/pull/48) and disputed S01 labels from [#71](https://github.com/DenisSergeevitch/whales2human/pull/71). |
| 2026-12-20 | @vezmenov · [#58](https://github.com/DenisSergeevitch/whales2human/pull/58) | [T-58](theories/current/spectral-entry.md) | Reuse [S06](#s06-depth-and-posture) from W02 and [S19A](#s19a-retagged-deployment) from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19). Match [S58B](#s58b-spectral-labels) labels and timing types to pressure, pitch and starts on eight dates. |
| 2026-12-20 | @DenisSamilton · [#18](https://github.com/DenisSergeevitch/whales2human/pull/18) | [T-18](theories/failed/acceleration.md) | Reuse [W02](discoveries/dive.md) sources. [S01](#s01-dominica-dialogues) roles, click times and recent starts aligned to [S06](#s06-depth-and-posture) acceleration, depth and pitch on [seven tags](experiments/README.md#recipient-acceleration). Tested the fixed +25% adjustment on 64 fast openings and fitted the effect using all 376 eligible cases. [S18](#s18-tag-fields) for field meanings. Replayed W02 on all 12 tags as a check. |
| 2026-12-20 | @vezmenov · [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) | [T02](theories/current/paired-opening.md) | Use [S01](#s01-dominica-dialogues) development and [S04](#s04-may-recordings) launch sheets from W03 plus [S19A](#s19a-retagged-deployment) from [#19](https://github.com/DenisSergeevitch/whales2human/pull/19). Predict second clicks. Check anonymous starts in [S05](#s05-birth-encounter) from W01 and [S62R](#s62r-remote-codas), with a waveform check on S62R. |
| 2026-12-20 | @vezmenov · [#70](https://github.com/DenisSergeevitch/whales2human/pull/70) | [T02](theories/current/bottom-pressure.md) | Reuse [S09](#s09-whalesonic) from F01. Match pulses from ten bottom recordings by two delays. Forecast irregular gaps and check competing waveforms, timing and buoy controls. |
| 2026-12-20 | @GusevV1987 · [#133](https://github.com/DenisSergeevitch/whales2human/pull/133) | [T-133](theories/failed/window-timing.md) | Reuse [S07](#s07-wham-clips) from W04 for exact overlaps, pulse energy, cut positions and timing matches. Reuse [S01 dialogues](#s01-dominica-dialogues) from W03 for two paired starts, prefix timing and held-back endings. No original recordings or tables included. |
| 2026-12-20 | @vezmenov · [#82](https://github.com/DenisSergeevitch/whales2human/pull/82) | [T-82](theories/failed/later-repertoire.md) | Reuse [S01](#s01-dominica-dialogues) from W04 with [S82R](#s82r-recording-identifiers) to identify companions and forecast the next observed date, keys 1–4930. |
| 2026-12-20 | @vezmenov · [#87](https://github.com/DenisSergeevitch/whales2human/pull/87) | [T02](theories/current/close-lead.md) | Reuse [S09](#s09-whalesonic) from F01 for synchronized peaks, station tracks and local lags. Match [S87M](#s87m-norway-annotations) WAV and human boxes to the original December file. |
| 2026-12-20 | @Bzunami · [#162](https://github.com/DenisSergeevitch/whales2human/pull/162) | [T02](theories/failed/sustained-lead.md) | [S19A](#s19a-retagged-deployment) timing and sources, [S01](#s01-dominica-dialogues) alternate calls and catalogue, [S04](#s04-may-recordings) transfer and unlabelled check, [S05](#s05-birth-encounter) attribution limit, [S06](#s06-depth-and-posture) motion, [S07](#s07-wham-clips) crop links, [S-T18](#s-t18-tag-wearers) wearers, [S-B25](#s-b25-dialogue-locators) earlier dialogue, [S-LR](#s-lr-coverage-search) source search and scale. |
| 2026-12-20 | @vezmenov · [#95](https://github.com/DenisSergeevitch/whales2human/pull/95) | [T-95](theories/failed/shared-foraging.md) | Reuse [S23](#s23-norway-sonar-states) from [#89](https://github.com/DenisSergeevitch/whales2human/pull/89), fit on nine other tags, align three simultaneous tags with [S95T](#s95t-norway-deployment-clocks) and forecast terminal buzz indicators. |
| 2026-12-20 | @vezmenov · [PR #5](https://github.com/DenisSergeevitch/whales2human/pull/5) | [T02 / #5](theories/failed/latest-gap.md) | Reuse [S01](#s01-dominica-dialogues) development dialogues and [S04](#s04-may-recordings) first worksheets from [W03](discoveries/paired-starts.md) sources. Score successive first gaps by local focal role, including alternate views and a disputed-sheet check. [Correction](theories/failed/latest-gap.md#checking-both-tags) checks complete gap vectors on both tags before choosing a view. May unchanged. No new external data. |
| 2026-12-20 | @TeaOwl [#61](https://github.com/DenisSergeevitch/whales2human/pull/61) | [T02](theories/failed/gap-change.md) | Reused [S01](#s01-dominica-dialogues) launch dialogues on March 2 and 26, 2015. Grouped local roles by recording, screened onset times and durations, compared changes between the first two gaps. On the other five development dates used all gaps to screen cross-tag matches and checked role assignments. |
| 2026-12-20 | @TeaOwl [#74](https://github.com/DenisSergeevitch/whales2human/pull/74) | [T02 Hawaii pace](theories/current/hawaii-pace.md) | Reused [S08](#s08-hawaiian-array), all three October minutes from [F01](theories/failed/rapid-invitation.md#hawaii) and three July minutes from [#55](experiments/pacific-arrival.sha256). No independent encounters added. Measured delays, assigned paths and compared periods. |
| 2026-12-20 | @TeaOwl [#100](https://github.com/DenisSergeevitch/whales2human/pull/100) | [T01 buzz depth](theories/failed/buzz-depth.md) | [S23](#s23-norway-sonar-states) minute-level depth and buzz bins, [S95T](#s95t-norway-deployment-clocks) relative alignment of 199a/b/c. Reuse from [#95](https://github.com/DenisSergeevitch/whales2human/pull/95) for a two-minute movement forecast. |
| 2026-12-20 | @TeaOwl [#100](https://github.com/DenisSergeevitch/whales2human/pull/100) | [T01 hour check](theories/failed/buzz-depth.md#hour-labels) | Reuse S23 and S95T above. Shift all starts by -7200 s following [#148](https://github.com/DenisSergeevitch/whales2human/pull/148) and [#157](https://github.com/DenisSergeevitch/whales2human/pull/157). No additional data. |
| 2026-12-20 | @vezmenov · [PR #108](https://github.com/DenisSergeevitch/whales2human/pull/108) | [T-108](theories/failed/early-entry.md) | [S01](#s01-dominica-dialogues), [S19A](#s19a-retagged-deployment), [S04](#s04-may-recordings), [S05](#s05-birth-encounter) · Reuse the [#19](https://github.com/DenisSergeevitch/whales2human/pull/19) start tables with [#7](https://github.com/DenisSergeevitch/whales2human/pull/7) audio inventory. Forecast an early return, check two waveform pairs and test timing-only allocation on [T-11](theories/failed/overlap.md) segments. |
| 2026-12-20 | @vezmenov · [PR #117](https://github.com/DenisSergeevitch/whales2human/pull/117) | [T-117](theories/failed/azores-turn.md) | [S01](#s01-dominica-dialogues), [S19A](#s19a-retagged-deployment), [S04](#s04-may-recordings), [S117A](#s117a-azores-audit) · Reuse the [#108](https://github.com/DenisSergeevitch/whales2human/pull/108) tagged views and screen. Score next roles on ten dates and the Azores audit. Compare peak levels on the film. |
| 2026-12-20 | @vezmenov · [PR #126](https://github.com/DenisSergeevitch/whales2human/pull/126) | [T-126](theories/current/coda-sonar.md) | [S62R](#s62r-remote-codas), [S120](#s120-dominica-pulse-intervals) · Join twelve names from [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) and [#120](https://github.com/DenisSergeevitch/whales2human/pull/120). Check raw forecasts, clip coverage, clocks and sample reuse. |
| 2026-12-20 | @vezmenov · [PR #129](https://github.com/DenisSergeevitch/whales2human/pull/129) | [T-129](theories/current/role-free.md) | [S01](#s01-dominica-dialogues), [S05](#s05-birth-encounter), [S62R](#s62r-remote-codas) · Recount [#104](https://github.com/DenisSergeevitch/whales2human/pull/104) on development views. Compare uniform starts and whole-train shifts. Use [#62](https://github.com/DenisSergeevitch/whales2human/pull/62) birth and Remote timestamps without labels. |
| 2026-12-20 | @vezmenov · [PR #151](https://github.com/DenisSergeevitch/whales2human/pull/151) | [T-151](theories/failed/duration-before-entry.md) | [S19A](#s19a-retagged-deployment), [S04](#s04-may-recordings) · Audit linked pair availability, predict duration from earlier openings and history. Reuse T-58 views and T02 sheets. |
| 2026-12-20 | @ildarshidullin-png · [#119](https://github.com/DenisSergeevitch/whales2human/pull/119) | [T-119](theories/failed/buzz-peaks.md) | Reuse [S101B](#s101b-buzz-tables), [S101T](#s101t-paired-tag-times) and [S95T](#s95t-norway-deployment-clocks) from [#101](https://github.com/DenisSergeevitch/whales2human/pull/101) and [#95](https://github.com/DenisSergeevitch/whales2human/pull/95). Correct attachment labels using [S148M](#s148m-norwegian-minute-records) via [#148](https://github.com/DenisSergeevitch/whales2human/pull/148). Reselect earlier buzzes and retest peak counts against pitch variation, timing controls and hindsight bounds. |

For a new entry use the date, owner, linked PR number, experiment ID, linked source IDs and exact use. Record new inputs, reuse and corrected credit explicitly. For a change that uses no research source, state what changed and write “No new data or external material.” A proposal distinguishes planned sources from those already used.

## S01 Dominica dialogues

**Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas**, with Project CETI and the Dominica Sperm Whale Project. [Contextual and combinatorial structure in sperm whale vocalisations](https://doi.org/10.1038/s41467-024-47221-8), *Nature Communications* (2024). [Versioned repository](https://github.com/Project-CETI/sw-combinatoriality/tree/7228c8eed2cc27ddd23b74c51aeccec9d762389e).

- [sperm-whale-dialogues.csv](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) supplies timing, deployment and local role labels. SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
- [DominicaCodas.csv](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv) supplies the older 2005–2012 subset in W04. SHA-256 `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`.
- The paper carries CC BY 4.0. We found no standalone license in this code repository at that revision. We link to its files and do not bundle them. The replay scripts use the seven development dates in [the methods](experiments/README.md#which-recordings-count). F04 preserves the original one-time score on six later dates.

## S02 Pacific codas

**Taylor A. Hersh, Shane Gero, Luke Rendell, Maurício Cantor, Lindy Weilgart and colleagues**, including the Pacific field and archive teams credited in [Evidence from sperm whale clans of symbolic marking in non-human cultures](https://doi.org/10.1073/pnas.2201692119), *PNAS* (2022). See the [complete author and contributor list](https://pmc.ncbi.nlm.nih.gov/articles/PMC9478646/).

[OSF project](https://osf.io/ae6pd/) · [Pacific table, version 2](https://osf.io/download/9hwmj/?version=2) · [Data dictionary and correction](https://osf.io/download/2jhd4/). We use the intervals for all eligible rows in `pacific_coda_data.csv`, including longer sequences outside the paper's main classification. SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`. The archive's November 2022 correction concerns duration. We sum the intervals ourselves. No separate dataset license was apparent in the project metadata. Retrieve from OSF.

## S03 Galapagos codas

**Gašper Beguš**, depositor of [Spectral properties of sperm whale coda vowels off Galápagos Islands, Ecuador](https://osf.io/xbaur/) (2026). [CSV](https://osf.io/download/tgn2u/) named `codasp.galapagos.20260423.csv`. We use dates and intervals only, independently of the vowel categories. SHA-256 `7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d`. No separate dataset license was apparent in the project metadata. Retrieve from OSF. The archive is separate from S02, which itself contains some Galápagos recordings.

## S04 May recordings

**Guy Gubnitsky, Yaly Mevorach, Shane Gero, David F. Gruber and Roee Diamant**. [Automatic detection and annotation of eastern Caribbean sperm whale codas](https://doi.org/10.1038/s41598-025-97009-z), *Scientific Reports* (2025). [Annotation worksheets](https://drive.google.com/drive/folders/18QCPA8cVxPD4j2qKmZoVAfSkJGHuSi5K) and [audio](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE).

May 20 and 23, 2018. [Input inventory](experiments/README.md#other-recordings) identifies the first worksheet of each selected file. W03 uses an acoustic reassessment of `sw140b_Coda_27`. We preserve the distinction between the recording and its original labels. Use the source terms for the public folders. No audio or spreadsheets are included here.

## S05 Birth encounter

**Yaniv Aluma, Zethra Baron, Ricardo Barrett, Courtney Baumgartner, Gašper Beguš and colleagues**, Project CETI, the Dominica Sperm Whale Project and the University of Haifa annotation team. [Description of a collaborative sperm whale birth and shifts in coda vocal styles during key events](https://doi.org/10.1038/s41598-025-27438-3), *Scientific Reports*. [Full credits and supplements](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022504/).

The [Haifa annotation CSV](https://drive.google.com/file/d/15y5Yt0IKtH9wzFNWkyzNdDUnhp-a62Kn/view) corresponds to the first supplementary workbook. The 17 segments represent one encounter on 8 July 2023. SHA-256 `a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7`. The paper has a CC BY-NC-ND 4.0 notice. We link to the source files and report aggregate calculations.

## S06 Depth and posture

**Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen**. [The active space of sperm whale codas](https://doi.org/10.1242/jeb.246442), *Journal of Experimental Biology* (2024). [Mendeley Data, version 2](https://doi.org/10.17632/msvscjgtfp.2), 6 February 2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We aligned 10 Hz pressure and orientation measurements with S01. We filtered depth, estimated earlier descent speed and coded future shallow visits. [Dive decisions](experiments/dive-events.csv) are our derived classifications. No original sensor traces are included. The [replay instructions](experiments/README.md#dive-forecasts) identify the files and processing.

[T-37](theories/current/entry-motion.md) uses tag-frame acceleration A, pitch and pressure for the seven selected S01 wearers and adds `sw16_103aprh10.mat` from the same v2 archive, SHA-256 `5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d`. We computed short-window movement summaries, aligned by file seconds, without redistributing measurements.

The [W03 array test](theories/failed/vertical-order.md) uses the same team's separate vertical array in the v2 release, all 30 deployment 1 multichannel WAV files from 13 April 2018. [Input names and SHA-256](experiments/vertical.sha256). The published methods describe five hydrophones spaced at 20 m and use 1,536 m/s for propagation calculations. We use this as a nominal benchmark. Filtering, pulse matching, timing bounds and exclusions are ours. No source audio included.

[T-58](theories/current/spectral-entry.md) uses pressure and pitch at 10 Hz for seven W02 development tags and `sw16_103aprh10.mat` from the same v2 archive, SHA-256 `5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d`. We computed levels and two-second changes, aligned by file time.

## S07 WhAM clips

**Orr Paradise, Pranav Muralikrishnan, Liangyuan Chen, Hugo Flores García, Bryan Pardo, Roee Diamant, David F. Gruber, Shane Gero and Shafi Goldwasser**. [WhAM](https://arxiv.org/abs/2512.02206), NeurIPS 2025. Audio collected by the [Dominica Sperm Whale Project](https://www.thespermwhaleproject.org/). [DSWP dataset](https://huggingface.co/datasets/orrp/DSWP), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). W04 uses our reassignment of a quieter, overlapping series in stereo clip `1301.wav`. No sound is redistributed.

[T-133](theories/failed/window-timing.md) uses [all 1,501 numbered WAVs](https://huggingface.co/datasets/orrp/DSWP/tree/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be) from the public release, including 219 stereo 120 kHz files for the format-specific check. SHA-256 of the concatenated binary SHA-256 digests in numeric file order 1–1501 is `69315b65931c9075e6c6fc0040f745825bfaf19fcbe0377202300ec74f7571ea`. The [dataset card](https://huggingface.co/datasets/orrp/DSWP/blob/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be/README.md) describes mixed recording systems and missing per-file metadata. Candidate links to the seven S01 development dates are our calculations, not supplied labels.

## S08 Hawaiian array

**NOAA Pacific Islands Fisheries Science Center**. [Hawaiian Islands Cetacean and Ecosystem Assessment Survey 2017, towed array data](https://doi.org/10.25921/e12p-gj65), edited and annotated for the 2022 DCLDE workshop in Oʻahu. [Dataset, citation and detection records](https://www.soest.hawaii.edu/ore/dclde/dataset/). F01 uses six-channel recordings from field encounters 121, 196, 264 and 266. [Sample times](theories/failed/rapid-invitation.md#hawaii). Follow the archive's attribution and reuse guidance. We report counts only.

[T02](theories/current/pacific-arrival.md) uses the [survey workbook](https://storage.googleapis.com/noaa-pifsc-bioacoustic/metadata/DCLDE2020%20DetectionData.xlsx) and six-channel audio on nine other dates. [Detection and sighting identifiers, dates and workbook hash](experiments/pacific-arrival-plan.md) · [Original FLAC names and SHA-256](experiments/pacific-arrival.sha256). We filtered samples, matched waveforms by relative arrival and compared predicted gaps. These assignments and timing summaries are ours. Link to the archive for the recordings and metadata.

[Hawaii pace](theories/current/hawaii-pace.md) uses the same NOAA release
(accessed 2026-12-20), [six FLAC hashes](experiments/hawaii-pace.sha256)
and [DCLDE2020 DetectionData.xlsx](https://storage.googleapis.com/noaa-pifsc-bioacoustic/metadata/DCLDE2020%20DetectionData.xlsx)
(SHA-256 `ab8d868a0ba0c9f9485bf46f5d6c12d98cfba4ef405680c3b5ecbb4c6e43895c`).
Used the 1705 and 1706 Array sheets for spacing and odontocete detection
sheets for encounter and species codes. No audio or survey tracks bundled.
October 28 20:40 through 20:42 UTC overlaps both F01 sets (266).
July 16 03:50 through 03:52 UTC matches three #55 hashes (53).

## S09 WhaleSonic

**Jörg Rychen, Arvid Berg, Jerome Cohen, Isabel Driscoll, Alexander Eckerle, Valeria Falletta, Olga Filatova, Lena Gies, Pascale Hatt, Adrian Hiss, Franziska Krimmer, Corinna Lorenz, Joseph Mine, Charlotte Mommsen, Florian Schmidt, Rik Ubaghs, Kaja Wierucka and Richard Hahnloser**. [WhaleSonic, hydrophone array recordings of cetaceans in northern Norway, 2023–2024](https://doi.org/10.3929/ethz-b-000722140), ETH Zurich (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). F01 compares relative arrivals measured from the 2 January 2024 18:18:30 UTC excerpt. The time differences and interpretation are ours.

For [T02](theories/current/array-pace.md) we used the archive’s recording overview and the first minute on 15 December 2023, first three minutes on December 1, 7 and 24, January 1 and 11 (2024). [Sample hashes](experiments/array-pace.sha256) identify the exact recording names, buoys and slices. Rec-B and Rec-D except Rec-A replaces D on December 1. We filtered the pressure samples, estimated relative delays and scored local paths. All assignments are ours. No audio, coordinates or third-party code included. The dated F01 example is separate. Its other Norway windows are unspecified.

[T02](theories/current/bottom-pressure.md) uses [ten bottom FLAC files](experiments/bottom-pressure.sha256) from nine dates and the simultaneous 19 December 2023 buoy file `2023-12-19--21-55-13--01-42-19.hdf5` (SHA-256 `7b5d85bd830bd8f319fc897bfac1aa5ef3e458f15f73628a507adff4d34ce254`). [Buoy slices and channel layout hashes](experiments/bottom_buoys.py). We selected the original periods with `Recordings/recording_overview.xlsx` (SHA-256 `813576277097ad2489b29be07b93de081e599902fb86f7b4f4fd67e232e7726d`) and used archive timing documentation. The [plan](experiments/bottom-pressure-plan.md) lists excerpt times. Filtered peaks, path assignments, levels relative to recent history, timing and forecast comparisons are our calculations. No coordinates or recordings included.

## S10 Crow study

**Maddie Cusimano, Benjamin Hoffman, Carlos Guzón-García and colleagues**. [Repertoire-behavior mapping reveals signal functions in cooperatively breeding crows](https://sciety.org/articles/activity/10.64898/2026.04.02.715916), [preprint](https://doi.org/10.64898/2026.04.02.715916) (2026). The inspiration for F01 was pairing a vocal signal with an independently measured action. We designed the whale-specific rhythm test. No crow data, figures or code were used.

## S11 Cover

The maintainer supplied the original 2688 × 1376 illustration. We used OpenAI image generation to redraw the lettering and instrument display for clarity. The [updated cover](assets/sperm-whale-coda-2x.webp) is a lossless 1752 × 897 WebP displayed at up to 876 pixels wide. Its traces and labels are illustrative and play no role in the analysis.

## S12 Autoresearch

Udit Goenka, [Autoresearch v2.2.2](https://github.com/uditgoenka/autoresearch/tree/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch) (2026), [MIT license and copyright notice](.agents/skills/autoresearch/LICENSE). The [bundled skill](.agents/skills/autoresearch/SKILL.md) adapts the [Classic loop](https://github.com/uditgoenka/autoresearch/blob/050e30dc4ba0974b03f2873111b9901ec3211390/.agents/skills/autoresearch/autoresearch.md) for whale communication research. It derives the study design from the repository, records failed predictions, checks independent encounters and prepares a single contribution. Only the research workflow is included. This is a method credit.

## S109P Source ledgers

**whales2human contributors**, [PRs 1–99](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+sort%3Acreated-asc) (2026). [Snapshot index](experiments/source-heads.tsv) gives the contributor fork, exact head and SHA-256 of `SOURCES.md` for each PR observed on 20 December. T-109 compares headings, citations and declared file hashes. The project's [MIT license](LICENSE) covers original work. The audit links the public records without republishing ledgers or extending rights to external material.

The file comparison reuses [S19A](#s19a-retagged-deployment), **Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant**, [Exploring statistical relations between coda sequences of Dominica sperm whale pairs](https://doi.org/10.1080/09524622.2026.2684665) (2026), from Dominica Sperm Whale Project recordings. We checked `dswp-2014-2016-retagged-maor-2025.csv` at [01abf1b](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/tree/01abf1bbd6724ede58e8ae8c6710c88385349aa2) and [aab40e2](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/tree/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93). Both give the [reported hash](experiments/source-audit.md#reproduce-the-snapshot). The repository's license file says Apache 2.0 while the README says MIT. Separate CSV terms are unclear. No whale data are bundled or scored here.

## S18 Tag fields

**Mark Johnson**, Sea Mammal Research Unit, University of St Andrews.
[Calibrating DTAG-3 sensor data](https://soundtags.wp.st-andrews.ac.uk/files/2013/03/d3tag2whale.pdf)
(February 2013, steps 5–7 and 11). Used to interpret the three columns of
`A` and the sampling rate `fs` in the processed [S06](#s06-depth-and-posture)
files. The document describes the toolbox license. Separate reuse terms for
the guide are unclear. We link to it and use no toolbox code.

## S19A Retagged deployment

**Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant**. [Exploring statistical relations between coda sequences of Dominica sperm whale pairs](https://doi.org/10.1080/09524622.2026.2684665), *Bioacoustics* (2026). Field recordings by the Dominica Sperm Whale Project. We use the authors’ [retagged table](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv), SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. For [#37](https://github.com/DenisSergeevitch/whales2human/pull/37) we use only sw103a, 12 April 2016, with their focal assignment, REC, start times and click intervals. [T-114](theories/failed/masked.md) reuses sw103a and checks role assignments on the seven S01 development dates against this same table. These checks add no independent observations. We reconstruct click times and discard pairing and derived history fields. Other tags overlap earlier material. The [repository license](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/LICENSE) is Apache 2.0. No separate dataset license identified. Link only.

T-58 uses focal assignment, local roles, REC, start times and click intervals for 106a, 114b, 119b, 061b, 078a, 085a, 090a and sw103a, plus simultaneous tags only to flag duplicate credits.

[T-49](https://github.com/DenisSergeevitch/whales2human/pull/49) also uses sw119a, sw119b, sw078a, sw078c, sw090a and sw090b. Check both focal flags by tag, onset and four gaps at S01 precision. Of 254 views, 250 agree and four have no match. The primary comparison is undirected. These labels describe the same S01 recordings and add no independent encounters. The repository README mentions MIT, its LICENSE specifies Apache 2.0 and separate terms for the CSV are unclear. No source data are redistributed.

T-151 uses those same eight views, including the four pair indexes and presence of past codas for a separate diagnostic inspired by [@RenatBogdanov](https://github.com/DenisSergeevitch/whales2human/pull/117#issuecomment-7889797599). The main comparison reconstructs durations and histories from local roles and click times only.

For the T02 lead-runs audit reuse the same full 3,933-row file. Check assignments across all 23 tag streams and select one per date. The historical local filename reflects the earlier subset. [Exact inputs and uses](experiments/lead-runs/README.md#reproduce) list the reuse of [S01](#s01-dominica-dialogues), [S04](#s04-may-recordings), [S06](#s06-depth-and-posture) and [S07](#s07-wham-clips) including the additional 14 tag series, 8 May FLACs and the full S07 inventory. The T02 branch ships no input recordings or original tables.

## S58B Spectral labels

**Gašper Beguš, Maksymilian Dąbkowski, Ronald L. Sprouse, David F. Gruber and Shane Gero**. [The phonology of sperm whale coda vowels](https://doi.org/10.1098/rspb.2025.2994), *Proceedings of the Royal Society B* (2026). Recordings by the Dominica Sperm Whale Project. [OSF deposit](https://osf.io/9t6qu/) and [field definitions at the pinned Project CETI revision](https://github.com/Project-CETI/coda-vowel-phonology/blob/be751b8761c87813754dba10ad7068a9e71367c0/README.9t6qu.md). [T-58](theories/current/spectral-entry.md) joins the eight S19A tags by coda number, checking wearer status and duration. We take timing type and human category from `codamd.csv` and automated category from `codasp.csv`. [SHA-256 and analysis](experiments/spectral_entry.py). No standalone dataset terms identified in the pinned repository or its metadata. Link only, no source tables redistributed.

## S62R Remote codas

**Project CETI, Dominica Sperm Whale Project and the University of Haifa annotation team**. [SpermWhales collection](https://drive.google.com/drive/folders/1HkGZcpYbrft3pGtqdt45bUZXVcrJVrdm), Remote, CETI22 and CETI23. Shared through Guy Gubnitsky and Roee Diamant, [Detecting the presence of sperm whales’ echolocation clicks in noisy environments](https://arxiv.org/abs/2401.00900) (2024). See also Guy Gubnitsky, Yaly Mevorach, Shane Gero, David F. Gruber and Roee Diamant, [Automatic detection and annotation of eastern Caribbean sperm whale codas](https://doi.org/10.1038/s41598-025-97009-z) (2025). Mudit Sinha and Sanika Chavan's [Rhythm of the Deep](https://arxiv.org/abs/2606.16084) (2026) helped locate the 33 remote files.

[T02](theories/current/paired-opening.md) uses all 33 matching [WAVs](https://drive.google.com/drive/folders/1RIA6S_0DYRkJsUUiu6bs8XOVEV4TL_Ha) and [Haifa XLS sheets](https://drive.google.com/drive/folders/1NJU28rnhKiCd9mpvk9QwfXN3_TN_geH9) in the [input manifest](experiments/paired-opening.sha256). We ordered the first-sheet rows by time and checked channel-one pulse shapes around annotated openings. No persistent role inferred. No separate dataset license identified in these folders. Link only. Audio and annotation files remain with the source.

[T-126](theories/current/coda-sonar.md) takes the twelve matching names in the IPI table from the [WAVs](https://drive.google.com/drive/folders/1RIA6S_0DYRkJsUUiu6bs8XOVEV4TL_Ha) and [Haifa XLS sheets](https://drive.google.com/drive/folders/1NJU28rnhKiCd9mpvk9QwfXN3_TN_geH9) in the [input manifest](experiments/coda-sonar.sha256). We use first-sheet click times and mono peak positions. No separate dataset license identified in the folders. Link only.

## S120 Dominica pulse intervals

**Yaly Mevorach, Alaa Maalouf, Guy Gubnitsky, Pernille Tønnesen, David F. Gruber, Daniela Rus, Dan Tchernov and Shane Gero**. [Predicting mesoscale movement of sperm whale units in the Caribbean based on social dynamics](https://doi.org/10.1038/s41598-025-23733-1), *Scientific Reports* 15, 39150 (2025). Gero and Mevorach collected observations. Mevorach and colleagues used the CETI detector, first-click filtering and manual detections where necessary.

[Project CETI workbook](https://github.com/Project-CETI/Predicting-Mesoscale-Movements-of-Sperm-Whale-Units-in-the-Caribbean-Through-Social-Dynamics/blob/547f93d41a4d0c8fc4fa2dc1bd36a9dd1d3aef0c/IPI_dataset.xlsx), SHA-256 `8e54f3e28d422e004c0f9be8ede57bc4be7744584ef63f45cf6561229749927e`. [T-126](theories/current/coda-sonar.md) takes dates, recording names, first-click TOA and phase IPI from sheets A, R and F&U on eight March 2023 dates. We sort marks and compare timing and peak positions with S62R. Same ID as [#120](https://github.com/DenisSergeevitch/whales2human/pull/120). The [article terms](https://creativecommons.org/licenses/by-nc-nd/4.0/) do not establish a separate license for the workbook. No workbook terms identified in the pinned repository. Link only.

## S82R Recording identifiers

**Roee Diamant, David F. Gruber, Shane Gero and Gašper Beguš**,
[Evidence for the influence of shipping underwater radiated noise on sperm whale coda structure](https://doi.org/10.1016/j.ecoinf.2026.103881)
(2026). Project CETI [Results.xlsx](https://github.com/Project-CETI/Database-for-ship-noise/blob/3c0fe9dc49c08c315995ae92e4de9045e07f2b82/Results.xlsx),
SHA-256 `eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29`.
Use the recording identifiers in `allcodas` for historical
[S01](#s01-dominica-dialogues) codas and check the keys, units,
dates, individual codes, click counts and first gaps. The independent
calculation uses the workbook intervals. No noise estimates used.
No separate license found in this repository at the linked revision.
Use original links only. Neither dataset is redistributed.

Credit the Dominica Sperm Whale Project for field collection and
attribution. For methods and limitations see **Shane Gero, Hal
Whitehead and Luke Rendell**, [Individual, unit and vocal clan level identity cues in sperm whale codas](https://doi.org/10.1098/rsos.150372)
(2016). Used for attribution context only. Sharma et al. and
Diamant et al. provide the two linked releases. The cross-day
comparison is our reanalysis.

## S87M Norway annotations

**Joseph Giacomo Mine, Pascale Hatt, Sumit Kumar Ram, Maris Basha,
Alon Cohen, Nianlong Gu, Leo Perrier, Quentin Gallot and Richard
Hahnloser**, [Annotating vocal activity segments of wild killer whales, humpback whales, sperm whales and fin whales from Norway](https://doi.org/10.5281/zenodo.24194869),
Zenodo release 13 November 2026, CC BY 4.0. Use the annotated
19 December WAV for clock checks, both annotation CSVs for species
marks, and Table 1 and methods from the guide (PDF SHA-256
`4505ad251ebd803aa0ac585e0c2cdc92d30efd99433131bdb91a49cb78913771`).
The [S09](#s09-whalesonic) team collected the underlying recordings.
These are overlapping views. [Input hashes](experiments/close-lead.sha256)
cover the WAV, CSVs and decoded S09 samples. Use the S09
`Recordings/recording_overview.xlsx` (SHA-256
`813576277097ad2489b29be07b93de081e599902fb86f7b4f4fd67e232e7726d`)
for selection and the [HDF5 windows](experiments/lead_download.py)
for buoy tracks and pressure. Timing alignment, filtering, path
matching and comparisons are our reanalysis. No positions, audio
or annotation tables included.
## S23 Norway sonar states

**Saana Isojunno, Charlotte Curé, Petter H. Kvadsheim, Frans-Peter
A. Lam, Peter L. Tyack, Paul J. Wensveen and Patrick J. O. Miller**.
[Sperm whales reduce foraging effort during exposure to 1–2 kHz sonar and killer whale sounds](https://doi.org/10.1890/15-0040),
*Ecological Applications* (2016). [Dryad release](https://doi.org/10.5061/dryad.241m4),
[CC0](https://creativecommons.org/publicdomain/zero/1.0/),
[Zenodo copy](https://zenodo.org/records/5014421).
`spermwhale_sonar_state_series.csv` SHA-256
`a799d02b8ef790b66005969f33911f926817a714216d50e3bd691a710e8e6797`.
ID follows [#89](https://github.com/DenisSergeevitch/whales2human/pull/89).
T-95 uses tag ID, seconds since attachment, depth, ODBA, exposure
phase, RL and the team's binary buzz annotations. Hold out all
three sw05_199 deployments. No estimated behavior states used.

## S95T Norway deployment clocks

**Valeria Teloni, Mark P. Johnson, Patrick J. O. Miller and Peter
T. Madsen**, [Shallow food for deep divers. Dynamic foraging behavior of male sperm whales in a high latitude habitat](https://doi.org/10.1016/j.jembe.2007.10.010),
*Journal of Experimental Marine Biology and Ecology* (2008).
[Author-hosted article](https://marinebioacoustics.wordpress.com/wp-content/uploads/2018/04/teloni_et_al_2008a.pdf)
SHA-256 `2ff54b9186b8a87b1600a0ccba0c48468d2ebc3167c266f7e14f37c262860d5f`.
Credit the 2005 field and click annotation team. Use the UTC
attachment times for 199a, b and c in Table 1, the description
of focal click detection and the visual observation limits. No
separate open article license assumed. Only derived summaries
and original timing and forecast code are included.

## S101B Buzz tables

Saana Isojunno and Patrick J. O. Miller,
[Movement and Biosonar Behavior During Prey Encounters Indicate That Male Sperm Whales Switch Foraging Strategy With Depth](https://doi.org/10.3389/fevo.2018.00200),
*Frontiers in Ecology and Evolution* (2018). Fieldwork and data access
by Mark Johnson, Peter Madsen, the 3S crews and research teams. Credit
the authors for acoustic audits, detection, filtering, classifications
and movement measurements. The article is CC BY. No separate supplement
license assumed. We report derived scores and row locators only.

- [Data Sheet 1](https://public-pages-files-2025.frontiersin.org/articles/417124/file/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1),
  SHA-256 `2b11e1a81e552916a49a3a494ad588dddaa992a8d728b25bd2f1cdc9897b7be5`.
  Only `IsojunnoMiller_2018_btab.csv` for sw05_199a/b/c, sw17_182a/b
  and sw17_186a/b. Reconstruct chronology using starts and durations.
  Use the presence of a class for study inclusion, earlier movement,
  depth, peak counts, rates and quality for prediction, and pitch variance
  for scoring. No R objects or raw click data used.
- [Supplementary Table 2](https://public-pages-files-2025.frontiersin.org/articles/417124/file/Table_2.DOCX/417124_supplementary-materials_tables_2_docx/1),
  SHA-256 `2e9516dfbd40c5e72aff419fd97e84b04e7912011ead343e02e344986551b0c1`,
  for field definitions and filtering. Same archive and IDs as
  [#101](https://github.com/DenisSergeevitch/whales2human/pull/101).

## S101T Paired tag times

Frans-Peter Lam, Petter H. Kvadsheim, Saana Isojunno, Sander van
IJsselmuide, Paul J. Wensveen, Rune Roland Hansen, Lise D. Sivle,
Lars Kleivane, Lucía Martina Martín López, Benjamin Benti, René Dekeling
and Patrick J. O. Miller, [The 3S-2017 cruise report](https://publications.tno.nl/publication/34627071/pohdo8/TNO-2018-R10958.pdf),
TNO 2018 R10958 (2018), SHA-256
`1a3e36322a4ab6c0104925e7a4bc829a7347bf060e8b95fb05a7310462c50889`.
Tables 3.7–8 give tag attachment, detachment and experimental runs
for the July 1 and 5 pairs. Read compact UTC times as HH:MMSS.
Appendix C describes the magnetometer concern that informed our choice
of pitch. © TNO, all rights reserved. No reports or positions included.
Same 2017 report as [#101](https://github.com/DenisSergeevitch/whales2human/pull/101).

## S117A Azores audit

**Alec Burslem, Marga Cerdà, Txema Brotons, Luke Rendell, Mónica A. Silva and Rui Prieto**. [Headbutting Behavior Between Sperm Whales Documented Using Unoccupied Aerial Vehicles](https://doi.org/10.1111/mms.70153), *Marine Mammal Science* (2026). Field observations, acoustic and visual annotations and synchronized film by the original team. [Supplementary deposit](https://doi.org/10.17605/OSF.IO/GUDBK), Case 1, 12 August 2020, version 1. [T-117](theories/failed/azores-turn.md) orders CODA(S) blocks from [Aco_audit_case1.csv](https://osf.io/download/y3htf/?version=1) and computes channel-zero peak ranks from [Case1.mp4](https://osf.io/download/fvwcd/?version=1). Both SHA-256 values are in the [analysis](experiments/azores_turn.py). The [visual audit](https://osf.io/download/56b7j/?version=1), SHA-256 `fdbebdd5783435a92a66c69b2ad4a3f0e144d52d6d441ff7c020679cc95a8ef6`, was inspected for context only. Located via [#113](https://github.com/DenisSergeevitch/whales2human/pull/113). No separate data license identified in the deposit metadata. Link only. No original files redistributed.

## S-T18 Tag wearers

**Pernille Tønnesen, Shane Gero, Michael Ladegaard, Mark Johnson and Peter T. Madsen**. [First-year sperm whale calves echolocate and perform long, deep dives](https://doi.org/10.1007/s00265-018-2570-y), Behavioral Ecology and Sociobiology (2018), [Table 1](https://marinebioacoustics.wordpress.com/wp-content/uploads/2018/09/tonnesen-et-al-2018.pdf#page=5). Deployment metadata for 1 April 2015. Copyright Springer-Verlag GmbH Germany. Cite only. The table establishes who carried tags without establishing who emitted a given coda.

## S-B25 Dialogue locators

**Gašper Beguš, Ronald Sprouse, Andrej Leban, Miles Silva and Shane Gero**. [Vowel- and Diphthong-Like Spectral Patterns in Sperm Whale Codas](https://doi.org/10.1162/OPMI.a.252), Open Mind (2025), [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594577/#T3). Compare IDs of Pinchy's published dialogue against S19A on 31 March 2015. No figures or annotations copied. No separate data rights assumed.

## S-LR Coverage search

The [manual source search](experiments/lead-runs/search.md) identifies the papers, authors and relevant figures or releases for Mauritius, Tyler Schulz's dissertation and instrumentation leads. Inspected for availability of attributable consecutive social codas only, no material republished and no observations scored. Reuse [S08](#s08-hawaiian-array) and [S09](#s09-whalesonic) as archive leads. The [NOAA Ocean Service](https://oceanservice.noaa.gov/facts/sound.html) approximate speed of sound in water is used only to express a path difference at 1,500 m/s. Accessed 20 December 2026.

## S148M Norwegian minute records

Saana Isojunno, [Sperm whale response to continous vs pulsed sonar (dataset)](https://doi.org/10.17630/73a5ddb2-78b0-4e99-a56b-6fc6c48e8a7b),
University of St Andrews, 17 February 2020, CC BY 4.0.
Credit the 2005 and 3S field teams and [Isojunno et al. (2020)](https://doi.org/10.1242/jeb.219741)
for the observations, annotations and minute summaries. We used
`mtab` for seven recording origins and a check of starts against
known counts in UTC minutes. No positions or original rows redistributed.
Credit @Waland2 in [#148](https://github.com/DenisSergeevitch/whales2human/pull/148)
and @vezmenov in [#101](https://github.com/DenisSergeevitch/whales2human/pull/101)
for the recording-time correction and checks.

- [Manuscript_mtab_etab.Rd](https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434262/Manuscript_mtab_etab.Rd),
  SHA-256 `966fe64865e55ed970cfd2e1cc54f271b9daa00dc8ae6b5764fcb9c5e06860bb`.
- [Field definitions](https://pure.st-andrews.ac.uk/ws/portalfiles/portal/266434259/README.txt),
  SHA-256 `8606fbf638d88f5d49b99e3ed9c5ddeda60530c1aabe3a26ef2734bbcf49b1bd`.

## Adding credit

Keep source IDs stable. Add the researchers or data stewards, title, year, persistent link, recording or table identifiers, revision or checksum, license or unresolved terms, and what you changed or measured. Link to the full author list when shortening it. Give separate credit for field collection, annotation, code and later reuse where appropriate. Log a correction in a new PR if attribution changes. The [project MIT license](LICENSE) applies to original project work and grants no new permission over third-party material.
