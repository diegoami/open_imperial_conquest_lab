# Issue #23 · Fleet timing for a named passenger

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/23) · [Decision-layer results](../issue-17/README.md) · [Development plan](../../experiments/issue-23.json) · [Reserved seeds](holdout-seeds.json)

## Plan frozen before scored play

Compare three remake profiles on the same starts across all eleven nations. The control is the issue #15 early-pay Guard profile. The benchmark adds issue #17 fleet preparation. The candidate adds passenger matching. Guard, early mercenary pay, current recruitment, hiring, recovery, taxes and town defence use the same settings in every arm. Sea moves, embarkation, landing, eligibility for entering a hostile shore and Guard's intervention retain their native rules.

Development uses 16 new seeds per nation, for 176 starts and 528 campaigns. The plan SHA-256 is `597e0d8b54d90deae19cc7fd6d2f4a1f1bca20dad69d235630131b9630f14a38`. The independent reserve contains 40 starts per nation, for 440 starts, with SHA-256 `26d5be1fd0b5be841e1c22e97b6f26d9ba7f4d5ebbc1ed309066136f3132025c`. Both grids use the issue #17 game revision, human seat, player-visible planning, Focus v3 and formula battles between other nations. Replay every win.

Advance the unchanged candidate and both references to the reserve if the candidate matches or improves the control on wins, lost seats and mean cities, carries out fleet preparation or reuse, and records more on-time first landings than the control in the matched opportunities. Apply the same campaign and landing criteria to confirmation. Report the comparison with the issue #17 benchmark separately, with the size of its matched sample. Leave the reserve untouched if the candidate misses the development criteria.

## Fleet choices

The new switch uses the ordinary route ranking and the sea paths already available to the player. It looks for a useful overseas destination, a safe landing, and a named free army within a 14-turn estimated march and release horizon. It compares the estimated time to move the army, service and position an available carrier, sail the crossing, or wait for the ordinary scheduling point. It values the estimated saving using issue #17's city-per-turn scale and deducts the price and a quarter of upkeep for a new ship order. The advance order needs the existing cash reserve and a positive margin over the alternatives. The estimates use the nominal 12-turn construction time and the existing Strategist crossing pace. Supply, repair, launch waits and weather can make actual dates differ.

Use the native fleet orders and keep an early assignment for at most 24 turns while the opportunity remains viable. A named passenger gets preference among otherwise eligible stacks after existing follow-on passengers. An active crossing can continue under the ordinary route rules. The policy leaves a same-tile strait to native scheduling, respects an existing staffed route, and declines an active hostile landing without an established force already ashore.

The issue #17 fleet benchmark improved campaign outcomes but added 112 total passenger-turns of observed waiting, including 258 more in the supply or repair category. The new policy tests the specific prediction that matching a carrier to an army increases timely landings. [Issue #17 confirmation records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-17-confirmation/52417414772-1/fixed)

## Measurements

The primary behaviour measure is the share of matching first opportunities with the named army landing on the intended shore within 24 turns. The first snapshot is recorded before ordinary ferry orders. Match on decision turn, army ID, origin, destination, board and landing tiles, army location and strength in troops, treasury, unity and window. Report eligible and matching counts for each comparison. The issue #17 benchmark can change the campaign before the first match. Treat its matched subset as descriptive and retain every start for campaign comparisons.

Count missing, abandoned, late or unfinished landings as failures in the 24-turn measure, including early exits. Report elapsed time among completions alongside its denominator. Summarize fleet orders, recorded construction, position, supply or repair waits, and the actual treasury debits from build, supply and repair orders. Report wins, near wins, lost seats, paired city changes and national results for the complete grid.
