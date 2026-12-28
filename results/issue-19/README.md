# Issue #19 · Field-strength override for standing recruitment

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/19) · [Frozen grid](../../experiments/issue-19.json) · [Early-pay baseline](../issue-15/README.md) · [Budget-aware trial](../issue-12/README.md)

## Plan before play

Compare full Guard, early mercenary pay and current standing recruitment against the same policy with one field-strength exception. Keep local payment restrictions, native mercenary hiring, normal training towns and battalion sizes, and recovery off in both arms. Use player information, the human seat, Focus v3, formula for combat between other nations and repeated interrupted turns. The fixed grid has 40 fresh seed labels per nation across all 11, for 880 games. Replay every win. The frozen plan has SHA-256 `4b57f073a8cf9dc74fd335732e41fabde49166a81e753865abf0d52351a118e4`.

### When to change the order

Evaluate the first affordable scheduled archer order each turn. The same standing budget must also cover a standard heavy infantry battalion. Check existing armies within 60 points of land march cost from the training town, in nearest-first order. An army must have room for the battalion and an existing hostile town target it can already attack with its current siege strength. Require at least one visible hostile army in range of the friendly army or its target that the current defensive forecast judges dangerous. Use the existing threat radius and siege margin.

Compare the weakest defensive forecast across visible hostiles in range after hypothetically adding the standard archer versus the standard heavy infantry battalion to the friendly roster. Both additions use the human seat's earliest mobilization quality. Switch to heavy infantry only if it raises the minimum defensive win probability by at least 10 percentage points and preserves or improves the minimum expected fraction of troops retained. If the engine refuses the heavy order, try the scheduled archer. The ordinary rules still select where and when each battalion trains and where it goes later. The projected reinforcement is a comparison of roster compositions. Its timing and delivery can differ in play.

### Decision and measurements

Predict fewer field armies destroyed per 100 played rounds while holding or improving wins, lost seats and final cities. Apply [the lab rule](../../RULES.md). Report how often the first scheduled archer is considered and why it stays an archer or changes. Test in development that suitable cases trigger and the control trace matches the prior early-pay baseline. In the scored games, compare qualifying opportunities, accepted and refused overrides, the projected improvement in win probability, field losses on offence and defence, training mix and spend, and city counts at rounds 100 and 200. Report final cities, paired changes, near wins and seat-loss causes by nation. Forecast gains describe the chosen situations and use the same evaluation in both arms.
