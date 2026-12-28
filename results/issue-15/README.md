# Issue #15 · Early mercenary pay and army recovery

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/15) · [Frozen grid](../../experiments/issue-15.json) · [Previous recovery trial](../issue-9/README.md)

## Plan before play

Test what happens when the Strategist pays mercenaries while it still has access to a town. At the end of its turn, after marching, inspect each land army adjacent to an owned or non-hostile town. If it has mercenary wages due and an underfunded purse, transfer the difference between the current purse and one estimated quarter of pay plus 20 talents, with the target capped at 1,000. Use the same wage estimate as the existing quarter-end pass and keep that pass. All transfers use the existing order and the existing local payment rule.

Play all four combinations of early pay and same-turn field-army recovery. Current recruitment, native mercenary hiring, full Guard, local payments and the usual settings stay fixed. Use player information, the human seat, Focus v3, formula for combat between other nations and repeated interrupted turns. The primary comparison is `pay` against `guard`, with recovery off in both. The fixed grid has 40 fresh seed labels per nation across all 11, for 1,760 games. Replay every win. The frozen plan has SHA-256 `9af9a41cedf23af3c7cb3e79329f98966a40e4df45a804cbfbe56dd06f31fd55`.

## Decision and measurements

Predict fewer mercenary desertions from sustained access to town funding, with an improved or comparable campaign outcome. Apply [the lab rule](../../RULES.md) to wins, lost seats and final cities. Report the four arms for all nations and separately for Ptolemaic, Seleucid and Carthage. Inspect repayment pressure in smaller nations using unpaid-seat losses, city pace and other causes of elimination. A commander who is away from a town, has no mercenary bill, or has enough in the purse should receive no new transfer.

Record the number of eligible payment opportunities, accepted and refused transfers, and talents transferred through the early-pay rule. Compare desertion per campaign and per played round. Report field armies destroyed in attack and defence, recovery actions, towns lost by cause, cities at rounds 100 and 200 and paired city differences. For early pay, compare `pay` with `guard` and `pay-recovery` with `recovery`. Compare `recovery` with `guard` and `pay-recovery` with `pay` for the effect of recovery. The recovery and pay interaction is the difference of those paired differences. Review Seleucid separately following its earlier regression. This comparison uses one recruitment policy throughout. A pay-by-recruitment comparison belongs on separate seeds.

## Verified result

**Early pay passed the campaign check and cut mercenary desertions roughly in half.** With recovery off, early pay increased wins from 30 to 63, reduced lost seats from 150 to 141, and added **10.77 ± 3.98 final cities** per game (paired mean and one standard error). Most additional wins came from the three largest nations. Macedonia lost three more seats and averaged 26.75 fewer final cities under early pay alone. Keep it under review.

All 1,760 campaigns match the frozen 440 starts and four policy combinations. All 218 wins replayed successfully over 719,472 steps. The six permanent files match the workflow's collected artifact byte for byte. The run used lab revision `e4f21f50dded3c620ac176e3256283b9a0bfe9fd` and engine revision `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52276420120) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-15/52276420120-1/fixed)

| Outcome, all 11 nations | Guard | Early pay | Recovery | Pay and recovery |
|---|---:|---:|---:|---:|
| Wins / near wins / lost seats | 30 / 53 / 150 | 63 / 64 / 141 | 47 / 47 / 135 | 78 / 39 / 131 |
| Mean final cities | 172.04 | 182.81 | 177.88 | 185.14 |
| Mean cities at rounds 100 / 200 | 65.93 / 90.38 | 68.50 / 93.76 | 66.65 / 92.00 | 68.79 / 96.16 |
| Mercenary deserters per campaign | 510,323 | 240,006 | 529,196 | 236,197 |
| Mercenary deserters per 100 played rounds | 139,323 | 66,335 | 143,883 | 64,736 |
| Armies destroyed defending / attacking | 3,232 / 726 | 3,337 / 715 | 2,912 / 667 | 3,097 / 751 |
| Field armies destroyed per 100 played rounds | 2.456 | 2.545 | 2.212 | 2.397 |
| Lost seats due to unpaid troops / unpopularity / conquest | 65 / 43 / 42 | 66 / 39 / 36 | 66 / 30 / 39 | 59 / 41 / 31 |
| Towns lost by storm / defection | 19,685 / 1,705 | 20,246 / 1,477 | 19,773 / 1,473 | 19,808 / 1,505 |
| Same-turn recoveries, merge / refit | — | — | 4,370 / 481 | 4,482 / 475 |

The early-pay arms logged 69,013 and 68,048 accepted transfers, with 14.41 million and 14.26 million talents moved through the new pay pass, respectively. All observed early-pay attempts were accepted. These amounts describe transfers to army purses. They include money that would otherwise have been transferred at quarter end. All metrics are computed across played games. The higher field destruction rate with early pay accompanies substantially less loss to desertion.

### Paired effects

| Policy change | Wins gained / given up | Change in lost seats | Paired final city difference |
|---|---:|---:|---:|
| Add pay with recovery off | 48 / 15 | −9 | +10.77 ± 3.98 |
| Add pay with recovery on | 48 / 17 | −4 | +7.26 ± 4.05 |
| Add recovery with early pay off | 33 / 16 | −15 | +5.84 ± 3.21 |
| Add recovery with early pay on | 36 / 21 | −10 | +2.33 ± 3.31 |

The combined arm led the aggregate outcomes. The interaction in final cities was −3.51 ± 4.41, the change in the effect of early pay when recovery was enabled. The matched results leave that interaction uncertain. Recovery again cleared the aggregate check without early pay. The earlier Seleucid win regression did not recur on these seeds. Its wins rose from 10 to 13 with recovery alone, and from 22 to 25 when recovery was added to early pay. Seleucid still finished with 4.50 fewer cities on average and two additional lost seats when recovery was added to pay.

### Largest nations

Ptolemaic, Seleucid and Carthage accounted for 29 of the 33 added wins in the primary comparison. Across these 120 starts, early pay alone added **21.75 ± 5.08** final cities and left lost seats at one. Across the other eight nations, wins rose from zero to four and lost seats fell from 149 to 140. Unpaid-seat losses rose by one in this group, from 65 to 66. The remake result supports testing a general early-pay baseline with the smaller nations tracked separately.

| Outcome, three largest nations | Guard | Early pay | Recovery | Pay and recovery |
|---|---:|---:|---:|---:|
| Wins / near wins / lost seats | 30 / 43 / 1 | 59 / 44 / 1 | 45 / 36 / 3 | 74 / 27 / 4 |
| Mean final cities | 293.07 | 314.82 | 301.94 | 312.28 |
| Mercenary deserters per campaign | 1,034,587 | 496,598 | 1,016,409 | 484,137 |

### Nation review

Each cell gives wins / lost seats / mean final cities over 40 games. [Full per-nation campaign and defence records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-15/52276420120-1/fixed)

| Nation | Guard | Early pay | Recovery | Pay and recovery |
|---|---:|---:|---:|---:|
| Ptolemaic | 16 / 0 / 319.77 | 21 / 1 / 326.00 | 22 / 2 / 320.93 | 34 / 1 / 329.10 |
| Seleucid | 10 / 0 / 304.23 | 22 / 0 / 326.00 | 13 / 1 / 307.18 | 25 / 2 / 321.50 |
| Carthage | 4 / 1 / 255.20 | 16 / 0 / 292.45 | 10 / 0 / 277.73 | 15 / 1 / 286.25 |
| Rome | 0 / 7 / 218.60 | 1 / 3 / 239.40 | 0 / 8 / 211.15 | 2 / 6 / 225.45 |
| Greece | 0 / 4 / 244.95 | 3 / 6 / 252.85 | 1 / 0 / 261.88 | 0 / 2 / 248.22 |
| Macedonia | 0 / 13 / 170.95 | 0 / 16 / 144.20 | 0 / 15 / 152.95 | 0 / 13 / 169.15 |
| Media | 0 / 9 / 172.00 | 0 / 6 / 196.85 | 1 / 4 / 186.75 | 1 / 7 / 188.53 |
| Armenia | 0 / 32 / 42.75 | 0 / 31 / 49.77 | 0 / 28 / 58.67 | 0 / 29 / 57.73 |
| Bithynia | 0 / 24 / 70.30 | 0 / 23 / 70.42 | 0 / 22 / 74.40 | 1 / 21 / 80.78 |
| Thracia | 0 / 24 / 83.40 | 0 / 21 / 100.15 | 0 / 19 / 99.22 | 0 / 18 / 117.83 |
| Numidia | 0 / 36 / 10.30 | 0 / 34 / 12.78 | 0 / 36 / 5.83 | 0 / 31 / 12.00 |

With early pay alone, Macedonia's unpaid-seat losses stayed at five while total lost seats rose from 13 to 16. The harm in that arm cannot be attributed to an observed increase in Macedonia's unpaid-seat endings. Check what happens when recruitment and pay timing are varied at fixed recovery on a new matched grid.
