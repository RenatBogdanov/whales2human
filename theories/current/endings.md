# T03 · Who decided that the call ended?

**Question.** Does the slowdown in [W01](../../discoveries/closing.md) predict a genuine ending, or does it partly anticipate how researchers draw a boundary around a run of clicks?

This is a good first project for someone who has access to a new, independently annotated collection. The [fourth-click result](../../discoveries/fourth-click.md) is vulnerable to the same problem when two voices overlap.

## Annotation-flow check (2026-12-20, exploratory)

Before any audio work, the boundary question can be half-settled from the annotations themselves. Every coda in [S01](../../SOURCES.md#s01-dominica-dialogues) and [S05](../../SOURCES.md#s05-birth-encounter) carries a start time and a role label, so the caller's own click stream can be reconstructed inside each recording window. The frozen [plan](../../experiments/ending_silence-plan.md) (committed before any silence was tabulated) predicted opposite signatures: a real ending silences the same whale; an annotation cut leaks fast continuations.

[Replay](../../experiments/README.md#ending-silence):

- **No caller-specific pause.** After a W01 hit, the same role's next coda arrives at 0.86× (S01, 62 scored hits) and 1.02× (S05, 77 hits) its own non-trigger median. At the role-window level: 9/19 and 10/16 above 1.0. The biological "the caller rests after finishing" reading failed.
- **No cut signature either.** On S01 zero of 62 post-ending continuations start under 0.3 s — and zero for ordinary codas too. The three sub-0.6 s joins (windows `sw061b002_14375`, `sw078a001_3209`) begin with their own fast openings, not with a slowing tail left over from the previous row.
- **Endings cluster.** The coda following a W01 hit is itself a hit in 40/65 S01 cases (61.5%) against a 2.4% base rate, and 11/77 (14.3%) against 1.4% on S05. Slow trains come in bouts, which explains why the rule transfers without any unique final "word".

The annotated boundary therefore matches a real pause in the caller's stream, but the pause is an ordinary inter-coda interval, not a post-ending rest. W01 remains a structural forecast of the annotated stream. Limits: two annotated collections, one clan, and annotator omissions in the 0.1–0.2 s range are invisible to this test — only audio can close that.

## Remaining decisive test

The 18 candidate joins (3 on S01, 15 on S05, listed by the script) are the exact places where a missed click could still hide. A blind audio recount of those boundaries — the [waveform search](https://github.com/DenisSergeevitch/whales2human/pull/7) with its positive control repaired, or an equivalent detector — settles the annotation-cut question for these collections. An independently annotated recording from another clan remains the transfer test.

## Proposed test (original)

Use the [100 ms rule](../../discoveries/closing.md#try-it-by-ear-or-by-hand) unchanged. Find a separate recording with enough sound after the supposed ending to establish whether another click belongs to the same train. Keep a second annotator blind to the rule and existing boundary. Record uncertainty, overlap and plausible echoes. If a click cannot be assigned, show the range of scores over the plausible readings.

Compare with calls at the same click number, elapsed time and initial pace. Repeat the comparison leaving out sequences whose available recording length forces a success. Report eligible starts, abstentions, scored forecasts, matched cases and independent dates. A large raw fraction can be uninformative if the comparison calls also stop.

**What would change our minds?** Losing the advantage over matched calls on independently marked recordings would weaken the interpretation of a biological ending cue. A consistent advantage across recording teams would strengthen the structural claim. [Exactly one click left](../failed/one-click-left.md) has already failed as a general rule.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
