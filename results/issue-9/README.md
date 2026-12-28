# Issue #9 · Recovery for threatened field armies

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/9) · [Frozen plan](../../experiments/issue-9.json) · [Guard replication](../issue-6/README.md) · [Recruitment trial](../issue-7/README.md)

## Plan before play

Compare full Guard with the same policy plus a recovery decision for ordinary marching armies. Keep current standing recruitment, standard mercenary hiring, local treasury payments and all three Guard switches in both arms. Reserve a fixed grid of 40 fresh seed pairs for each of the 11 nations, for 880 campaigns. Use the same pinned remake, human seat, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win. The frozen plan has SHA-256 `d33336efab27e597dead98c8b46d249c8799bebcc053f6600750e4a467d8d320`.

The native Strategist can approach an ally in danger and merge on a later pass. The candidate can complete a merge during the same marching decision or go to a safe tile beside an owned town for standard hiring. Start only when an army has a dangerous, visible, hostile opponent within the usual 11-tile limit according to the existing defensive forecast. It considers roster composition, troop count, unit quality and morale. Evaluate recovery after an acceptable native field strike has had its chance. Recruiters, ferry parties and capital-strike parties use their existing logic.

Prefer a legal same-turn merge within both army caps with a friendly partner that has already acted or has no moves left. Check the combined roster against visible hostiles near the destination. A join spends the partner's remaining moves. Otherwise use a reachable safe tile beside an owned town with an affordable eligible mercenary and enough prospective supply. Use the same supply and hiring routine at the destination. If neither recovery is available, proceed with the ordinary March decision. No forced recovery hold extends into the next turn.

## Decision and measurements

Predict fewer field armies destroyed per 100 played campaign rounds, with a similar or better campaign outcome. Apply [the lab rule](../../RULES.md) to verified wins, lost seats and mean final cities. Report near wins, paired city difference, results by nation, rounds 100 and 200 city counts, offensive and defensive destruction, and causes of seat loss. Terminal city counts carry forward for early endings.

Count threatened March decisions and observable merge or refit options in both arms. A forecast-only threat is a dangerous matchup where no dangerous opponent clears the native raw field-strength comparison. It is a proxy for the value of the full forecast, which includes several factors besides composition. Count accepted merges and refits and moves that failed to produce a hire. Follow the surviving army ID after each intervention. Report whether it is visible on land at its next observed turn end and whether it pursues a target or participates in an attack, siege or bombardment within three turns. These follow-ups describe treated actions. An absent ID could have embarked, been merged again or been destroyed. Finishing the campaign can end observation.
