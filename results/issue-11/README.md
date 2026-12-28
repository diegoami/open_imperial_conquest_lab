# Issue #11 · Replace one in four archer orders

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/11) · [Primary frozen plan](../../experiments/issue-11.json) · [Size development plan](../../experiments/issue-11-development.json) · [Previous recruitment trial](../issue-7/README.md)

## Primary plan before play

Compare full Guard with the same policy plus a standard 15,000-man light infantry battalion in every fourth affordable scheduled archer slot. Train archers in that slot if the replacement exceeds the existing budget or the game refuses it. Advance the archer counter on successful orders. Use actual ordered headcount for price, quarterly pay, the existing recruitment budget and mobilization. Keep the heavy infantry schedule, ordinary light infantry fallback, recruitment towns, mercenary hiring, full Guard, local payments and recovery configuration fixed. Different campaign outcomes can still change how many heavy infantry battalions and mercenaries are acquired.

Play the full fixed grid of 40 fresh seed pairs for each of the 11 nations, with 880 campaigns. Use human privileges, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win. The frozen plan has SHA-256 `b31f3d308aeae61e1fa93cbc5e3d1e0b500b352bcc6002ba0dcff65a72811450`.

Report wins, near wins, lost seats and final cities, paired changes and the nation comparison. Use [the lab rule](../../RULES.md). Track accepted substitutions, fallbacks and rejections, actual sizes trained, training cost and regular quarterly pay attributable to accepted orders, hires, sampled roster mix, men mobilized, desertion, field destruction on attack and defence per 100 played rounds, pace and seat-loss causes. Regular quarterly pay from orders is the liability those orders add, independent of how long the units last. The standard light battalion costs 150 talents up front and 75 a quarter. The archer battalion costs 68 and 17.

## Development screen for battalion size

Screen seven matched policies on a disjoint grid of four seeds per nation, 308 games. Use current recruitment, the same cadence with heavy infantry, and light infantry in sizes of 6,000, 8,000, 10,000, 12,000 and 15,000. Only the substituted battalion changes size. The light options cost 60, 80, 100, 120 and 150 talents to train, with quarterly pay of 30, 40, 50, 60 and 75. The screen plan has SHA-256 `dc7addcb03b807f1ffc5681bd06982aa21b8b31bce7adf4eb7cd4c2f534ab980`. Its games are development evidence.

The 15,000-man primary comparison runs on all 440 pairs regardless of the screen. A smaller light battalion qualifies for a separate size confirmation only if it completes replacements, passes the campaign check against current recruitment on the development grid, and improves mean paired cities over the 15,000-man variant by more than one standard error. Select the qualifying size with the largest paired city gain over 15,000, breaking exact ties toward the smaller size. Keep the heavy comparator diagnostic. Any selected smaller size uses the frozen 440-seed grid independently of the size screen. Base size selection only on the development records.

## Verified primary result

**Keep current recruitment.** Replacing one in four scheduled archers with standard light infantry failed all three campaign checks. It produced six fewer wins, 42 more lost seats and a paired mean loss of **22.85 ± 4.52 final cities** (one standard error). Nine of the eleven nations ended with fewer cities on average. The largest declines were Macedonia (−81.18), Media (−45.80) and Bithynia (−39.03).

All 880 campaigns match the frozen grid of 40 fresh seed pairs for each of the 11 nations. All 66 wins replayed successfully over 221,507 steps. Both arms used current mercenary hiring, full Guard, local payments and the same recovery settings. The resolved profiles differ only in the archer replacement. The publication matches all six files in the Actions artifact byte for byte. The run used lab revision `12e71880a25dbcfe51482028be3a567a16c9694a` and engine revision `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52263162263) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-11/52263162263-1/fixed)

| Outcome | Current under Guard | Every fourth archer replaced |
|---|---:|---:|
| Wins / near wins / lost seats | 36 / 42 / 120 | 30 / 42 / 162 |
| Mean final cities | 178.27 | 155.43 |
| Mean cities at rounds 100 / 200 | 67.62 / 93.49 | 57.93 / 77.09 |
| Armies destroyed defending / attacking | 3,186 / 771 | 3,208 / 657 |
| Field armies destroyed per 100 played rounds | 2.339 | 2.464 |
| Campaign rounds | 169,180 | 156,845 |
| Training orders, heavy / archer / light infantry | 48,458 / 41,943 / 395 | 40,388 / 28,500 / 8,934 |
| Men mobilized from standing orders | 442,185,000 | 473,490,000 |
| Training spend | 31,986,174 | 27,510,900 |
| Quarterly pay per accepted order, mean | 40.2 | 46.0 |
| Light infantry mercenary battalions hired | 37,534 | 30,987 |
| Heavy / archer share of sampled army slots | 49.6% / 32.0% | 46.9% / 26.0% |
| Seat losses due to unpaid troops / unpopularity / conquest | 56 / 36 / 28 | 79 / 54 / 29 |

The candidate gained 23 wins and gave up 29, with seven shared wins and 381 shared non-wins. Final cities improved in 165 pairs, fell in 232 and tied in 43. Rates divide each arm's total field destructions by its own played rounds. Raw attacking losses fell during the shorter campaigns, while total field destruction per 100 rounds rose 5.4%. The candidate mobilized 7.1% more men from standing orders despite fewer accepted orders, and the city deficit was already visible at round 100. The run measures the combined effect of composition and battalion size under the same game and budget rules.

All accepted archer-slot counts satisfy the every-fourth rule. Of 9,106 fourth slots eventually filled, 8,575 became the standard light battalion and 531 fell back to archers. The log also counts repeat attempts when neither order went through. Those include 686 budget rejections and 7,089 game refusals of a replacement. The candidate's 8,934 light infantry training orders include 359 from the ordinary schedule and 8,575 from substitution.

| Nation | Wins, current → candidate | Lost seats, current → candidate | Mean final city difference |
|---|---:|---:|---:|
| Ptolemaic | 16 → 14 | 1 → 2 | −4.23 |
| Seleucid | 12 → 13 | 1 → 0 | +2.58 |
| Carthage | 8 → 3 | 1 → 1 | −18.30 |
| Rome | 0 → 0 | 3 → 8 | −14.88 |
| Greece | 0 → 0 | 1 → 2 | −20.90 |
| Macedonia | 0 → 0 | 11 → 23 | −81.18 |
| Media | 0 → 0 | 10 → 17 | −45.80 |
| Armenia | 0 → 0 | 25 → 31 | −25.40 |
| Bithynia | 0 → 0 | 16 → 25 | −39.03 |
| Thracia | 0 → 0 | 22 → 17 | +1.63 |
| Numidia | 0 → 0 | 29 → 36 | −5.80 |

## Verified size screen (development)

All 308 campaigns match the frozen 44 paired starts and all 23 wins replayed over 74,276 steps. The permanent files match the workflow artifact byte for byte. Every replacement profile gave up wins and ended with fewer cities than current Guard in this development grid. The 6,000-man light battalion did best among the light variants by cities and field-army survival. It missed the campaign check with two wins versus seven for current Guard. No size qualified for confirmation under the registered rule. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52272113439) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-11-development/52272113439-1/fixed)

| Substitution | Wins / near wins / lost seats | Mean final cities | Paired city change vs current | Paired city change vs 15,000 light | Field armies destroyed per 100 rounds | Accepted substitutions / archer fallbacks | Men mobilized |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current | 7 / 2 / 12 | 175.11 | — | — | 2.235 | — | 42,905,500 |
| Heavy | 4 / 4 / 13 | 170.39 | −4.73 ± 11.19 | — | 1.903 | 752 / 242 | 42,396,000 |
| Light, 6,000 | 2 / 5 / 12 | 166.77 | −8.34 ± 13.91 | +22.34 ± 11.47 | 1.890 | 967 / 4 | 43,928,500 |
| Light, 8,000 | 4 / 3 / 15 | 164.41 | −10.70 ± 13.73 | +19.98 ± 14.72 | 2.373 | 957 / 10 | 44,991,500 |
| Light, 10,000 | 2 / 3 / 14 | 162.02 | −13.09 ± 14.54 | +17.59 ± 16.57 | 2.099 | 951 / 20 | 46,221,000 |
| Light, 12,000 | 2 / 5 / 12 | 153.00 | −22.11 ± 13.92 | +8.57 ± 13.38 | 2.456 | 947 / 29 | 48,096,500 |
| Light, 15,000 | 2 / 5 / 19 | 144.43 | −30.68 ± 14.68 | — | 2.465 | 786 / 50 | 43,053,000 |

Paired city errors are one standard error over the 44 starts. The 6,000-, 8,000- and 10,000-man candidates each improved over the standard light battalion by more than one standard error. All missed the required campaign check against current Guard. The pattern supports testing composition and manpower pressure together, with the full-size result and the smaller-battalion screen interpreted at their own sample sizes.
