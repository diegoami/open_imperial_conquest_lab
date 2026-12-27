# Issue #4 · Guard versus local over 240 pairs

The registered comparison hit a reproducible lab adapter crash. No campaign verdict can be drawn from the incomplete grid. [Issue #4](https://github.com/diegoami/open_imperial_conquest_lab/issues/4) · [Paired campaigns run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740)

## Registered comparison

The fixed plan calls for 480 campaigns across 240 paired seeds, with 40 pairs each for Media, Seleucid, Ptolemaic, Carthage, Rome and Macedonia. Both arms use town-only treasury transfers. Guard also checks projected post-siege exposure and can interrupt recruiting and ferry assignments. The lab revision is `86cfae5abb7aa0ac29937d880f7818d99db134c7` and the remake revision is `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Frozen plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/86cfae5abb7aa0ac29937d880f7818d99db134c7/experiments/guard-large.json)

## Failure and repair

Shard 3 produced 9 of its 30 assigned campaign records. Seleucid seed `451781342` failed in the `guard` arm. The recruiter chose an exit outside the range of every hostile near its starting tile, but within range of another visible hostile. The adapter took the minimum forecast retention over the starting threats still near the exit. That set was empty, so `Strategist.Interrupt` threw `InvalidOperationException`. [Failed job](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/job/161225565173) · [Partial shard artifact](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/artifacts/17987219336)

The pinned build reproduced the failure locally on the same seed. The repair scores retention against visible hostiles near the exit. The repaired build matched the first 39 trace entries and completed the diagnostic campaign at the time limit. All 21 lab tests passed. [Lab adapter fix](https://github.com/diegoami/open_imperial_conquest_lab/pull/5)

## Recommendation

Keep `guard` out of live play pending a complete comparison. The repair can change guard decisions, so reserve fresh paired seeds and commit a new plan before testing the repaired candidate in Actions. Require the complete grid and replay every victory. [Decision rule](../../RULES.md)
