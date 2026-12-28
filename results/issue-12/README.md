# Issue #12 · Recruit within the campaign budget

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/12) · [Development plan](../../experiments/issue-12.json) · [Reserved confirmation](../../experiments/issue-12-confirmation.json) · [Fixed light infantry trial](../issue-11/README.md)

## Plan before play

Compare full Guard with native recruitment, fixed two-heavy-infantry-to-one-archer recruitment, and recruitment that ranks all five standard battalion types for each affordable order. Cross all three recruitment policies with early pay and quarter-end-only pay. Keep recovery off, and hold the current sizes, training towns, mercenary selection and hiring, local payment restrictions and full Guard fixed. Use human privileges, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win.

Use a development grid of 12 fresh seed labels per nation across all 11, for 792 games. Reserve a separate 40 per nation for an independent two-arm confirmation. Early pay passed [the fixed campaign comparison](../issue-15/README.md) with recovery off, so the primary budget-aware comparison keeps early pay on. Advance the adaptive arm only if it passes the aggregate campaign check against that baseline and the development records show more emphasis on heavy infantry in surplus than under pressure, with accepted alternatives when heavy infantry was unaffordable. The fixed two-heavy-to-one-archer comparison at each payment timing is diagnostic. The development plan has SHA-256 `9b6da09944d98064ea9cb189c90fa787cb9eacac82222c4e3f9e3736abceada0`. The confirmation plan has SHA-256 `c8b062532dce925e5f8a7fb8a9be28362cfaa7b541a433757e96d62d7b78505d`.

### Economic rule

Compute projected quarterly net income after visible upkeep and quarterly pay for standing orders already placed on this turn. Set the order ceiling to the lower of the native standing budget and treasury above its existing credit floor after reserving two quarters of any projected deficit. Evaluate every standard battalion that fits the resulting budget. If an affordable alternative exists, there is no special wait for heavy infantry. The engine still applies the existing legal order checks.

Define fiscal support as the lower of the budget as a fraction of 1,800 talents and projected net quarterly income as a fraction of 180 talents, with each fraction clamped to 0–1. Both denominators equal three standard heavy infantry bills at their respective horizons. Target heavy share moves linearly from 15% to two thirds as support rises. Archer share moves from 55% to one third. The remaining target share covers light infantry and both cavalry types. Score each affordable option by estimated field weight and siege contribution, favouring groups that are underrepresented in the last 12 purchases. Divide the score by a cost and mobilization penalty. Up-front cost and four quarters of pay contribute more to the penalty when support is low. Archer siege contribution is triple headcount, following the pinned rules. The scores are a proxy for force contribution.

The player read does not expose a live mobilization percentage. Estimate the marginal burden from unit headcount and known home-town population. Apply a higher penalty to larger increments for six turns after the game reports the cap, and retain the real cap and training slots as enforced by the engine. There are no nation-specific thresholds or hidden observations. Recompute the budget, upkeep projection and recent mix after each accepted order.

### Measurements

Compare actual standing orders by type, direct training spend, quarterly pay added, men mobilized, standard mercenaries hired, estimated composition, and the economy band at each adaptive purchase. Report wins, near wins, lost seats and causes, mean final cities and paired changes by nation, cities at rounds 100 and 200, and losses on attack and defence per 100 played rounds. Compare each recruitment policy with current recruitment at the same payment timing. Estimate the pay-by-recruitment interaction as the difference between the two matched policy contrasts. Show the largest three nations separately and keep the development findings provisional. Apply [the lab rule](../../RULES.md) to campaign outcomes.

## Verified development result

**Keep current recruitment.** The budget-aware policy changed its purchases with fiscal conditions, but failed the campaign check at both payment timings. With early pay held fixed, it won **8 versus 19** games, lost **61 versus 42** seats, and finished with **35.98 ± 8.95 fewer cities** (paired mean and one standard error). It also lost more field armies per 100 played rounds. The registered gate stopped the comparison before confirmation. The reserved 440 pairs remain unplayed.

All 792 games match the six-arm grid of 132 fresh matched starts across 11 nations. Every one of the 84 wins replayed over 281,267 steps. The six permanent files match the workflow's collected artifact byte for byte. The run used lab revision `5cef94c0309f8cc5502b758a837b8d94e2f0e5ed` and engine revision `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52294213926) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-12/52294213926-1/fixed)

| Payment timing | Recruitment | Wins / near wins / lost seats | Mean final cities | Paired city change vs current | Field armies destroyed per 100 rounds |
|---|---|---:|---:|---:|---:|
| Quarter end | Current | 7 / 16 / 46 | 163.74 | — | 2.415 |
| Quarter end | Budget-aware | 4 / 9 / 59 | 142.80 | −20.94 ± 8.39 | 3.097 |
| Quarter end | Fixed two heavy to one archer | 21 / 10 / 55 | 150.37 | −13.37 ± 9.08 | 1.895 |
| Early | Current | 19 / 11 / 42 | 179.45 | — | 2.477 |
| Early | Budget-aware | 8 / 11 / 61 | 143.47 | −35.98 ± 8.95 | 3.372 |
| Early | Fixed two heavy to one archer | 25 / 11 / 63 | 150.55 | −28.91 ± 8.50 | 2.030 |

In the primary comparison the budget-aware arm gained two wins and gave up 13, with six shared wins. Its mean city counts were 59.75 and 79.77 at rounds 100 and 200, compared with 67.16 and 93.13 for current recruitment. Armies destroyed defending rose from 973 to 1,172 and attacking from 203 to 247. Unpaid-seat losses rose from 21 to 22, unpopularity from 12 to 32, and conquest fell from nine to seven.

### Did the recruiter respond to the economy?

| Adaptive orders | Quarter-end pay | Early pay |
|---|---:|---:|
| Heavy share of purchases under pressure | 344 / 9,287 (3.7%) | 372 / 10,187 (3.7%) |
| Heavy share of purchases in surplus | 9,061 / 10,704 (84.6%) | 8,221 / 9,490 (86.6%) |
| Orders placed when heavy infantry was unaffordable | 2,996 | 3,241 |

With early pay, budget awareness cut training spend from 8.79 million to 6.72 million talents and increased men mobilized from 123.65 million to 140.32 million. Light infantry orders rose from 110 to 3,628. Heavy infantry orders fell from 13,244 to 9,262 and archer orders from 12,212 to 8,950. Cavalry orders remained rare (25 across its 132 early-pay campaigns). The less expensive purchases put more men on the map while field armies survived less often. The size of an affordable battalion and its effect on field and siege performance both matter when judging value.

### Does early pay change the fixed-heavy result?

The fixed-heavy schedule gained 14 net wins with quarter-end pay and six with early pay. It lost more seats and ended with fewer cities at both payment timings. The interaction in final cities, expressed as the change in the recruitment effect from quarter-end to early pay, was **−15.54 ± 10.66**. For budget-aware recruitment the corresponding interaction was **−15.05 ± 9.86**. The estimates are provisional development results.

For Ptolemaic, Seleucid and Carthage together (36 matched starts), fixed-heavy recruitment raised wins from 7 to 20 with quarter-end pay and from 18 to 24 with early pay. With early pay it lost one seat versus zero for current recruitment and added 9.19 ± 7.70 cities. Budget-aware recruitment with early pay won 8 versus 18 and finished 25.42 ± 8.39 cities lower in this group. The nation results show why the largest seats and the full set need separate review.

| Nation | Primary wins, current → adaptive | Primary lost seats, current → adaptive | Paired final city difference |
|---|---:|---:|---:|
| Ptolemaic | 9 → 4 | 0 → 0 | −19.92 |
| Seleucid | 5 → 1 | 0 → 1 | −46.42 |
| Carthage | 4 → 3 | 0 → 0 | −9.92 |
| Rome | 0 → 0 | 2 → 5 | −56.58 |
| Greece | 1 → 0 | 2 → 4 | −48.67 |
| Macedonia | 0 → 0 | 4 → 9 | −98.83 |
| Media | 0 → 0 | 3 → 6 | −43.92 |
| Armenia | 0 → 0 | 6 → 6 | −8.25 |
| Bithynia | 0 → 0 | 8 → 9 | −15.33 |
| Thracia | 0 → 0 | 7 → 10 | −44.83 |
| Numidia | 0 → 0 | 10 → 11 | −3.17 |
