# Issue #12 · Recruit within the campaign budget

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/12) · [Development plan](../../experiments/issue-12.json) · [Reserved confirmation](../../experiments/issue-12-confirmation.json) · [Fixed light infantry trial](../issue-11/README.md)

## Plan before play

Compare full Guard with native recruitment, fixed two-heavy-infantry-to-one-archer recruitment, and recruitment that ranks all five standard battalion types for each affordable order. Each uses the current sizes, training towns, mercenary selection and hiring, local payments, full Guard and the same recovery settings. Use human privileges, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win.

Use a development grid of 12 fresh seed labels per nation across all 11, for 396 games. Reserve a separate 40 per nation for an independent two-arm confirmation. Advance the adaptive arm only if it passes the aggregate campaign check against current Guard and the development records show more emphasis on heavy infantry in surplus than under pressure, with accepted alternatives when heavy infantry was unaffordable. The fixed two-heavy-to-one-archer arm is diagnostic. The development plan has SHA-256 `e5ff4311900beca9984af6e21eef095c49bc71d7122f6f601da5019868c1459c`. The confirmation plan has SHA-256 `bedf42dce7602b1281b9ad2f63eea99b0398c37be43a869d0aa9f779296eff80`.

### Economic rule

Compute projected quarterly net income after visible upkeep and quarterly pay for standing orders already placed on this turn. Set the order ceiling to the lower of the native standing budget and treasury above its existing credit floor after reserving two quarters of any projected deficit. Evaluate every standard battalion that fits the resulting budget. If an affordable alternative exists, there is no special wait for heavy infantry. The engine still applies the existing legal order checks.

Define fiscal support as the lower of the budget as a fraction of 1,800 talents and projected net quarterly income as a fraction of 180 talents, with each fraction clamped to 0–1. Both denominators equal three standard heavy infantry bills at their respective horizons. Target heavy share moves linearly from 15% to two thirds as support rises. Archer share moves from 55% to one third. The remaining target share covers light infantry and both cavalry types. Score each affordable option by estimated field weight and siege contribution, favouring groups that are underrepresented in the last 12 purchases. Divide the score by a cost and mobilization penalty. Up-front cost and four quarters of pay contribute more to the penalty when support is low. Archer siege contribution is triple headcount, following the pinned rules. The scores are a proxy for force contribution.

The player read does not expose a live mobilization percentage. Estimate the marginal burden from unit headcount and known home-town population. Apply a higher penalty to larger increments for six turns after the game reports the cap, and retain the real cap and training slots as enforced by the engine. There are no nation-specific thresholds or hidden observations. Recompute the budget, upkeep projection and recent mix after each accepted order.

### Measurements

Compare actual standing orders by type, direct training spend, quarterly pay added, men mobilized, standard mercenaries hired, estimated composition, and the economy band at each adaptive purchase. Report wins, near wins, lost seats and causes, mean final cities and paired changes by nation, cities at rounds 100 and 200, and losses on attack and defence per 100 played rounds. Apply [the lab rule](../../RULES.md) to campaign outcomes.
