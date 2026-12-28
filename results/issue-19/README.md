# Issue #19 · Field-strength override for standing recruitment

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/19) · [Frozen grid](../../experiments/issue-19.json) · [Early-pay baseline](../issue-15/README.md) · [Budget-aware trial](../issue-12/README.md)

## Plan before play

Compare full Guard, early mercenary pay and current standing recruitment against the same policy with one field-strength exception. Keep local payment restrictions, native mercenary hiring, normal training towns and battalion sizes, and recovery off in both arms. Use player information, the human seat, Focus v3, formula for combat between other nations and repeated interrupted turns. The fixed grid has 40 fresh seed labels per nation across all 11, for 880 games. Replay every win. The frozen plan has SHA-256 `4b57f073a8cf9dc74fd335732e41fabde49166a81e753865abf0d52351a118e4`.

### When to change the order

Evaluate the first affordable scheduled archer order each turn. The same standing budget must also cover a standard heavy infantry battalion. Check existing armies within 60 points of land march cost from the training town, in nearest-first order. An army must have room for the battalion and an existing hostile town target it can already attack with its current siege strength. Require at least one visible hostile army in range of the friendly army or its target that the current defensive forecast judges dangerous. Use the existing threat radius and siege margin.

Compare the weakest defensive forecast across visible hostiles in range after hypothetically adding the standard archer versus the standard heavy infantry battalion to the friendly roster. Both additions use the human seat's earliest mobilization quality. Switch to heavy infantry only if it raises the minimum defensive win probability by at least 10 percentage points and preserves or improves the minimum expected fraction of troops retained. If the engine refuses the heavy order, try the scheduled archer. The ordinary rules still select where and when each battalion trains and where it goes later. The projected reinforcement is a comparison of roster compositions. Its timing and delivery can differ in play.

### Decision and measurements

Predict fewer field armies destroyed per 100 played rounds while holding or improving wins, lost seats and final cities. Apply [the lab rule](../../RULES.md). Report how often the first scheduled archer is considered and why it stays an archer or changes. Test in development that suitable cases trigger and the control trace matches the prior early-pay baseline. In the scored games, compare qualifying opportunities, accepted and refused overrides, the projected improvement in win probability, field losses on offence and defence, training mix and spend, and city counts at rounds 100 and 200. Report final cities, paired changes, near wins and seat-loss causes by nation. Forecast gains describe the chosen situations and use the same evaluation in both arms.

## Verified result

**Keep current recruitment.** The field-strength override fell short of the campaign check. Wins rose from 74 to 76, but lost seats rose from 118 to 131 and mean final cities fell by **5.43 ± 2.31** (paired mean and one standard error). Combined field-army destruction per 100 played rounds fell about 0.5%. Greece and Rome each lost five more seats and recorded some of the largest city declines.

All 880 campaigns match the frozen 440 pairs across the 11 nations. Each of the 150 wins replayed successfully over 491,386 steps. The six published files match the workflow's collected artifact byte for byte. The run used lab revision `7dc7eef380a007810d52ffd411331bf7b46f3491` and engine revision `5d153a74391c5d6099d90db4b591c0542db7ad42`. The resolved profiles differ only in `fieldStrengthOverride`. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52388072878) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-19/52388072878-1/fixed)

| Outcome | Current under early pay and Guard | Field-strength override |
|---|---:|---:|
| Wins / near wins / lost seats | 74 / 54 / 118 | 76 / 51 / 131 |
| Mean final cities | 195.25 | 189.83 |
| Mean cities at rounds 100 / 200 | 68.12 / 95.58 | 68.44 / 95.48 |
| Field armies destroyed defending / attacking | 3,316 / 786 | 3,226 / 800 |
| Combined field armies destroyed per 100 played rounds | 2.478 | 2.465 |
| Field battles | 32,124 | 31,071 |
| Played rounds | 165,537 | 163,309 |
| Field casualties | 421,544,265 | 413,036,823 |
| Men lost to desertion | 113,793,393 | 109,872,270 |
| Lost seats due to unpaid troops / unpopularity / conquest | 58 / 33 / 27 | 64 / 44 / 23 |
| Standing orders, heavy / archer / light infantry | 46,923 / 42,845 / 378 | 46,680 / 41,385 / 400 |
| Standing training spend | 31,123,960 | 30,882,180 |

In the matched pairs the override gained 23 wins and gave up 21, with 53 shared wins and 343 shared non-wins. Final cities improved in 124, fell in 135 and tied in 181. The small reduction in field-army losses per round came from defence. More armies were destroyed while attacking, despite fewer played rounds and field battles. Both arms had similar city counts at rounds 100 and 200. Early endings use terminal city counts at subsequent checkpoints.

### Did the decision change an order?

| Outcome of evaluating the first affordable scheduled archer | Current | Override |
|---|---:|---:|
| Considered | 65,337 | 64,906 |
| Heavy infantry over budget | 6,652 | 6,895 |
| No visible hostile armies | 7,280 | 7,330 |
| No nearby army already capable of taking its target | 31,992 | 32,649 |
| No dangerous army near the friendly army or its target | 14,453 | 14,010 |
| Forecast gain below threshold or worse retention | 2,122 | 1,589 |
| Eligible | 2,838 | 2,433 |
| Heavy infantry order accepted / refused | — | 893 / 1,540 |

The override placed at least one heavy infantry order in 304 of 440 games. In all 136 remaining pairs, the final state hashes matched exactly. The worst-matchup forecast improved by an average of 25.9 percentage points across the candidate's eligible projections, including refused orders. These were hypothetical immediate additions. The test did not establish that the battalion reached the army shown in the forecast or fought the enemy used to justify it. Eligibility counts also change as campaign paths diverge. The receipts distinguish an accepted order from a refusal and leave the reason for refusal unspecified.

### Nation review

Each row contains 40 pairs. The city difference is the override minus the current policy.

| Nation | Wins, current → override | Lost seats, current → override | Paired final city difference | Accepted overrides |
|---|---:|---:|---:|---:|
| Ptolemaic | 29 → 33 | 1 → 1 | +1.30 | 90 |
| Seleucid | 25 → 24 | 1 → 2 | −2.08 | 74 |
| Carthage | 15 → 14 | 0 → 0 | +2.70 | 73 |
| Rome | 1 → 0 | 4 → 9 | −13.10 | 139 |
| Greece | 1 → 2 | 2 → 7 | −22.95 | 97 |
| Macedonia | 1 → 0 | 13 → 12 | −2.98 | 74 |
| Media | 2 → 2 | 2 → 3 | −6.88 | 79 |
| Armenia | 0 → 0 | 23 → 24 | −4.53 | 73 |
| Bithynia | 0 → 1 | 20 → 23 | −16.83 | 72 |
| Thracia | 0 → 0 | 16 → 14 | +9.33 | 87 |
| Numidia | 0 → 0 | 36 → 36 | −3.70 | 35 |
