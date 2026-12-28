# Issue #11 · Replace one in four archer orders

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/11) · [Primary frozen plan](../../experiments/issue-11.json) · [Size development plan](../../experiments/issue-11-development.json) · [Previous recruitment trial](../issue-7/README.md)

## Primary plan before play

Compare full Guard with the same policy plus a standard 15,000-man light infantry battalion in every fourth affordable scheduled archer slot. Train archers in that slot if the replacement exceeds the existing budget or the game refuses it. Advance the archer counter on successful orders. Use actual ordered headcount for price, quarterly pay, the existing recruitment budget and mobilization. Keep the heavy infantry schedule, ordinary light infantry fallback, recruitment towns, mercenary hiring, full Guard, local payments and recovery configuration fixed. Different campaign outcomes can still change how many heavy infantry battalions and mercenaries are acquired.

Play the full fixed grid of 40 fresh seed pairs for each of the 11 nations, with 880 campaigns. Use human privileges, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win. The frozen plan has SHA-256 `b31f3d308aeae61e1fa93cbc5e3d1e0b500b352bcc6002ba0dcff65a72811450`.

Report wins, near wins, lost seats and final cities, paired changes and the nation comparison. Use [the lab rule](../../RULES.md). Track accepted substitutions, fallbacks and rejections, actual sizes trained, training cost and regular quarterly pay attributable to accepted orders, hires, sampled roster mix, men mobilized, desertion, field destruction on attack and defence per 100 played rounds, pace and seat-loss causes. Regular quarterly pay from orders is the liability those orders add, independent of how long the units last. The standard light battalion costs 150 talents up front and 75 a quarter. The archer battalion costs 68 and 17.

## Development screen for battalion size

Screen seven matched policies on a disjoint grid of four seeds per nation, 308 games. Use current recruitment, the same cadence with heavy infantry, and light infantry in sizes of 6,000, 8,000, 10,000, 12,000 and 15,000. Only the substituted battalion changes size. The light options cost 60, 80, 100, 120 and 150 talents to train, with quarterly pay of 30, 40, 50, 60 and 75. The screen plan has SHA-256 `dc7addcb03b807f1ffc5681bd06982aa21b8b31bce7adf4eb7cd4c2f534ab980`. Its games are development evidence.

The 15,000-man primary comparison runs on all 440 pairs regardless of the screen. A smaller light battalion qualifies for a separate size confirmation only if it completes replacements, passes the campaign check against current recruitment on the development grid, and improves mean paired cities over the 15,000-man variant by more than one standard error. Select the qualifying size with the largest paired city gain over 15,000, breaking exact ties toward the smaller size. Keep the heavy comparator diagnostic. Any selected smaller size uses the frozen 440-seed grid independently of the size screen. Base size selection only on the development records.
