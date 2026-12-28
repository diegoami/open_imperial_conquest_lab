# Issue #15 · Early mercenary pay and army recovery

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/15) · [Frozen grid](../../experiments/issue-15.json) · [Previous recovery trial](../issue-9/README.md)

## Plan before play

Test what happens when the Strategist pays mercenaries while it still has access to a town. At the end of its turn, after marching, inspect each land army adjacent to an owned or non-hostile town. If it has mercenary wages due and an underfunded purse, transfer the difference between the current purse and one estimated quarter of pay plus 20 talents, with the target capped at 1,000. Use the same wage estimate as the existing quarter-end pass and keep that pass. All transfers use the existing order and the existing local payment rule.

Play all four combinations of early pay and same-turn field-army recovery. Current recruitment, native mercenary hiring, full Guard, local payments and the usual settings stay fixed. Use player information, the human seat, Focus v3, formula for combat between other nations and repeated interrupted turns. The primary comparison is `pay` against `guard`, with recovery off in both. The fixed grid has 40 fresh seed labels per nation across all 11, for 1,760 games. Replay every win. The frozen plan has SHA-256 `9af9a41cedf23af3c7cb3e79329f98966a40e4df45a804cbfbe56dd06f31fd55`.

## Decision and measurements

Predict fewer mercenary desertions from sustained access to town funding, with an improved or comparable campaign outcome. Apply [the lab rule](../../RULES.md) to wins, lost seats and final cities. Report the four arms for all nations and separately for Ptolemaic, Seleucid and Carthage. Inspect repayment pressure in smaller nations using unpaid-seat losses, city pace and other causes of elimination. A commander who is away from a town, has no mercenary bill, or has enough in the purse should receive no new transfer.

Record the number of eligible payment opportunities, accepted and refused transfers, and talents transferred through the early-pay rule. Compare desertion per campaign and per played round. Report field armies destroyed in attack and defence, recovery actions, towns lost by cause, cities at rounds 100 and 200 and paired city differences. For early pay, compare `pay` with `guard` and `pay-recovery` with `recovery`. Compare `recovery` with `guard` and `pay-recovery` with `pay` for the effect of recovery. The recovery and pay interaction is the difference of those paired differences. Review Seleucid separately following its earlier regression. This comparison uses one recruitment policy throughout. A pay-by-recruitment comparison belongs on separate seeds.
