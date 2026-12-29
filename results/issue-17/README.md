# Issue #17 · Situational fleet, tax and town-defence decisions

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/17) · [Frozen development grid](../../experiments/issue-17.json) · [Reserved seed pairs](holdout-seeds.json) · [Baseline result](../issue-15/README.md)

## Result

Fleet preparation alone passed both development and confirmation. On 440 fresh pairs across all 11 nations, wins rose **64 to 69**, lost seats fell **129 to 127**, and paired final cities rose **1.26 ± 0.69**. Tax relief, town defence and the combined profile failed the development campaign check. The two grids produced 1,430 complete games and 213 verified winning replays. Guard, early pay, current recruitment and mercenary hiring were fixed.

The fleet policy produced more first boardings. It shifted the type of waiting and total observed passenger waiting rose. Keep the fleet policy as a lab candidate. The timings give mixed evidence for its intended wait reduction. The campaign check measures observed non-regression and does not establish stronger play. [Development records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-17/52408716000-1/fixed) · [Confirmation records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-17-confirmation/52417414772-1/fixed)

## Plan before play

Compare the exact early mercenary pay arm of issue #15, three profiles that each add one decision, and a profile that adds all three. Every arm uses full Guard, local payments, current standing recruitment and mercenary hiring, and recovery off. Use the pinned classical remake, player information, the human seat, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win.

Development uses ten fresh starts per nation for eleven nations. All five profiles play each start, for 550 games. The development plan has SHA-256 `bd7c9a1122f8b4a61119656a04a5422cc9a8b43db9325c49a4187e204cbedeb6`. The 440 completely disjoint confirmation pairs, 40 per nation, have seed-file SHA-256 `23dd5560461c38a86cfb233175278f5d9a840a461c4f15a365a2b771abbf6541`.

For confirmation, compare the early-pay Guard control with one frozen development profile without tuning that profile. Eligible development profiles must pass all three campaign comparisons and carry out the intended decision at least once. For the combined profile, each decision must carry out its intended action at least once. Rank eligible profiles by mean final cities, then fewer seats lost, then wins, then fewer switches, then profile name. If no profile qualifies, leave the reserve untouched and record the reason. Apply [the lab campaign rule](../../RULES.md) to the confirmation independently.

### Baseline evidence

The opening-state script [stratify.py](stratify.py) reproduces the [historical opening splits](opening-evidence.tsv) using Classical ownership, treasury and the player unity bands before the first turn. Four old grids reproduce the distinct outcomes of richer and smaller starting positions. For example, issue #7's fixed heavy recruitment finished 8.52 cities higher among seats that started with at least 20 towns and 36.69 lower among the rest. Issue #15's early pay improved both groups by 18.79 and 4.08 cities respectively. These groups also distinguish different nations. They serve as descriptive checks, and their cut points play no part in the new policy. [Recruitment grid](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-7/52217638911-1/fixed) · [Early-pay grid](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-15/52276420120-1/fixed)

The early-pay baseline in issue #15 lost 20,246 towns by storm over 159,195 played rounds. Use the absolute rate, 0.127 per campaign round, as a scale for the prospective value of time. The issue #19 early-pay control spent 31.12 million talents training and lost 20,694 towns by storm. Use the rounded scale of 1,600 talents per city to compare spending and delay. These are scale estimates from the remake. They do not identify counterfactual costs or capture rates for individual decisions. [Early-pay records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-15/52276420120-1/fixed) · [Recruitment control records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-19/52388072878-1/fixed)

### Choices and safeguards

At the usual tax decision, snapshot the player-visible position. Estimate cash pressure from the current planning reserve, training pressure from occupied slots, danger from the unity band and vulnerable towns, urgency from the remaining victory pace, and nearby sea demand from a feasible crossing. These are 0–1 estimates. Training slots serve as a proxy for mobilization pressure. Compare each available intervention in approximate cities gained or saved. The combined profile can select at most one active intervention per turn. Require a net gain above 0.15 cities and add a 0.10 switching cost for changing intervention type within three turns. A continuing enacted tax cut has a 0.05 margin during that period, subject to the budget safeguard.

| Switch | Intervention | Safeguards and counterexample |
|---|---|---|
| Fleets | Prepare one crossing ahead of the normal readiness check. Estimate remaining land work using recent visible city gains or the baseline rate scaled by the local army share. Value construction turns saved against 100 ships at 10 talents each and 300 talents of quarterly upkeep. | Require a useful overseas target, a viable land army, spare cash, no conflicting route and no idle fleet available. Keep the native build and landing rules. Same-tile strait crossings continue on their ordinary schedule. Recheck that the crossing remains useful when committing the order. |
| Taxes | Prefer a temporary low rate when the native plan would use high tax and nearby enemies can threaten vulnerable towns. Compare the projected protection value against the lost quarterly revenue. | Keep the rate when relief would cross the existing credit reserve over the next two projected quarters. The extra relief requires visible exposure and a high-tax baseline. |
| Town defence | Divert one suitable army toward a visible siege-capable rival threatening one of our towns. Credit vulnerable neighbouring towns when reported unity is low, discount late intercepts, and charge delay to the army's existing offensive objective. | Keep native strikes, staging, bombardment and Guard safety checks. Require a favourable attack forecast, an available army and a reachable step that avoids known danger. Let the usual action proceed when the opportunity has gone or no such step exists. |

### Measurements

Report each development profile separately against the paired control, including wins, near wins, lost seats and causes, city pace and final cities, field losses, paired standard errors and each nation's paired deltas. Count offered, eligible, selected, executed and unavailable proposals where observable. Report model benefits and costs as forecasts. For situations, use the fixed opening strata and first qualifying moments observed on the control trajectory. For single-switch arms, compare the corresponding pre-intervention point where both histories match. Keep later, changed campaign states descriptive.

Fleet receipts distinguish the order, completion, first eligible passenger, readiness at a friendly port and first accepted boarding. Passenger-turn categories use the first observed reason at a route and require a passenger at the loading shore who did not board on that turn. Supply and condition categories are observational. Record fleets gone before or after their first boarding separately, and count fleets with no observed boarding before campaign end. These groups include outcomes from the native fleet decisions in all arms.

### Preflight receipts

An unscored replay of old seed 281 matched the previous early-pay control's trace through round 150 after removing the new observation lines. The same seed in the combined profile produced these examples.

| Position | Native choice at the decision point | Observed intervention or safeguard |
|---|---|---|
| Ptolemaic, round 42 | The normal route readiness test kept the land objective active. | Prepared a fleet at round 42. The fleet completed and was ready at port at round 54. It disappeared at round 119 without ever recording a passenger, a case where building early produced no observed crossing. |
| Media, rounds 180–181 | The native calculation called for 40% tax, with 48 towns and 750 unity. | Cut to 10% and held at that rate on the next turn. |
| Greece, round 22 | The selected army could continue its normal order, with 30 towns and 650 unity. | Took a safe step toward a visible siege-capable rival and ended the turn on town defence. |
| Bithynia, round 1 | The public position qualified for relief before the reserve check. | Kept the planned tax rate when the two-quarter projection crossed the debt reserve. |
| Greece, round 141 | A same-tile strait crossing was available. | The planner skipped early fleet construction at that decision. |

The receipts verify that the interventions and safeguards can execute. They provide no estimate of campaign benefit.

## Development results

**Fleet preparation was the only profile to qualify for confirmation.** It added one win without increasing lost seats. The tax arm had 135 fewer town defections and two net additional wins, with four additional lost seats and three additional unpaid collapses. Town defence carried out 116 redirects and had fewer town losses, alongside one fewer win and more field armies destroyed per 100 rounds. The combined profile had the most wins and more lost seats than the control.

The fleet-only comparison agreed on the first eligible turn for all 17 starts with a control opportunity. Construction waits fell from 124 to 99 passenger-turns on those starts, position accounted for another 33 fewer waits across the full fleet arm, and total first boardings were almost identical. Average order-to-first-boarding was 29.19 rounds, up from 28.71 among fleets that reached the milestone. Earlier orders can lengthen the time measured from order without lengthening the wait at the shore. In this development grid, 93 of the 110 starts had no qualifying fleet decision. These data describe the development comparison with the unchanged policy reserved for independent confirmation. [Verified development records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-17/52408716000-1/fixed) · [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52408716000)

The grid contains **550 games** with **80 winning replays** across 266,420 verified steps.

| Arm | Wins | Near wins | Lost seats | Loss causes | Final cities | Paired city change ± SE | Win flips gained / lost | Campaign check |
|---|---|---|---|---|---|---|---|---|
| early-guard | 15 | 8 | 34 | Conquered 9, Unpaid 14, Unpopularity 11 | 180.53 | — | — | — |
| fleets | 16 | 11 | 34 | Conquered 9, Unpaid 14, Unpopularity 11 | 181.92 | +1.39 ± 0.70 | 1 / 0 | Pass |
| tax | 17 | 8 | 38 | Conquered 9, Unpaid 17, Unpopularity 12 | 178.84 | -1.69 ± 5.83 | 3 / 1 | More lost seats, lower mean cities |
| defence | 14 | 11 | 34 | Conquered 9, Unpaid 14, Unpopularity 11 | 178.88 | -1.65 ± 2.82 | 2 / 3 | Fewer wins, lower mean cities |
| combined | 18 | 8 | 36 | Conquered 9, Unpaid 18, Unpopularity 9 | 179.75 | -0.77 ± 6.45 | 5 / 2 | More lost seats, lower mean cities |


| Arm | Cities at rounds 100 / 200 | Armies destroyed defending / attacking | Destroyed per 100 rounds | Towns stormed / defected / cascading |
|---|---|---|---|---|
| early-guard | 65.75 / 85.15 | 869 / 177 | 2.64 | 5,001 / 444 / 233 |
| fleets | 65.75 / 85.15 | 859 / 180 | 2.62 | 4,929 / 445 / 233 |
| tax | 65.37 / 87.39 | 807 / 180 | 2.63 | 4,768 / 309 / 187 |
| defence | 65.51 / 84.55 | 879 / 183 | 2.72 | 4,743 / 388 / 179 |
| combined | 65.17 / 86.96 | 821 / 182 | 2.66 | 4,825 / 280 / 160 |

City snapshots carry early terminal counts forward. Cascade counts are included in defections. Each paired city error is one standard error.

### Decisions in play

| Arm | Decision | Enabled | Proposed | Eligible | Selected | Executed / games with execution | Mean forecast benefit / cost | Other observed dispositions |
|---|---|---|---|---|---|---|---|---|
| early-guard | fleet | No | 146 | 146 | 0 | 0 / 0 | — | same turn strait 501, idle fleet available 51 |
| early-guard | tax | No | 1,320 | 840 | 0 | 0 / 0 | — | debt reserve 1,121 |
| early-guard | defence | No | 3,095 | 769 | 0 | 0 / 0 | — | — |
| fleets | fleet | Yes | 21 | 21 | 21 | 20 / 17 | 1.89 / 0.20 | changed situation 1, same turn strait 499, idle fleet available 51 |
| fleets | tax | No | 1,312 | 834 | 0 | 0 / 0 | — | debt reserve 1,105 |
| fleets | defence | No | 3,053 | 763 | 0 | 0 / 0 | — | — |
| tax | fleet | No | 135 | 135 | 0 | 0 / 0 | — | same turn strait 463, idle fleet available 45 |
| tax | tax | Yes | 1,330 | 891 | 891 | 205 / 61 | 1.25 / 0.40 | held low 686, debt reserve 968 |
| tax | defence | No | 2,914 | 658 | 0 | 0 / 0 | — | — |
| defence | fleet | No | 105 | 103 | 0 | 0 / 0 | — | same turn strait 552, idle fleet available 50 |
| defence | tax | No | 1,188 | 719 | 0 | 0 / 0 | — | debt reserve 1,137 |
| defence | defence | Yes | 2,761 | 638 | 638 | 116 / 57 | 0.57 / 0.27 | changed situation 12, no safe step 67, native action first 443 |
| combined | fleet | Yes | 20 | 20 | 20 | 20 / 17 | 1.77 / 0.21 | same turn strait 509, idle fleet available 44 |
| combined | tax | Yes | 1,268 | 867 | 866 | 195 / 58 | 1.33 / 0.41 | held low 671, debt reserve 1,036 |
| combined | defence | Yes | 2,888 | 640 | 616 | 92 / 50 | 0.54 / 0.27 | changed situation 13, no safe step 90, native action first 421 |

A tax execution is an accepted cut from the current rate. A hold at 10% appears separately. Forecast means are in estimated cities per selected proposal.

### Fleet milestones and passenger waits

| Arm | Ordered | Completed | First eligible passenger | Ready at port | First boarding | Gone before boarding | Gone after boarding | Orders with no observed boarding |
|---|---|---|---|---|---|---|---|---|
| early-guard | 967 | 930 | 908 | 827 | 509 | 346 | 431 | 458 |
| fleets | 964 | 931 | 900 | 826 | 508 | 347 | 426 | 456 |
| tax | 963 | 929 | 893 | 825 | 511 | 344 | 440 | 452 |
| defence | 982 | 945 | 922 | 846 | 533 | 340 | 455 | 449 |
| combined | 988 | 958 | 916 | 849 | 524 | 348 | 452 | 464 |


| Arm | Mean order-to-milestone rounds in the same order | Construction waits | Position waits | Supply or repair waits | Other waits |
|---|---|---|---|---|---|
| early-guard | 12.00 / 12.04 / 15.16 / 28.71 | 424 | 569 | 1677 | 328 |
| fleets | 12.00 / 12.53 / 15.20 / 29.19 | 399 | 536 | 1668 | 319 |
| tax | 12.00 / 11.33 / 14.89 / 28.22 | 429 | 599 | 1531 | 265 |
| defence | 12.00 / 12.01 / 14.91 / 29.13 | 394 | 550 | 1600 | 277 |
| combined | 12.00 / 11.67 / 14.77 / 28.44 | 395 | 503 | 1472 | 251 |

Each elapsed mean uses only fleets with that observed milestone. The passenger counts are observations of turns at the loading shore, with at most one reason per passenger per turn.

### Nations and opening position

Each nation cell gives changes in wins, lost seats and final cities, in that order. A positive lost-seat change means more collapses.

| Nation | Control | fleets | tax | defence | combined |
|---|---|---|---|---|---|
| Ptolemaic | 8 / 0 / 331.80 | +0 / +0 / +0.00 | +0 / +0 / +0.00 | +0 / +0 / +0.20 | +1 / +0 / +1.50 |
| Seleucid | 5 / 1 / 313.30 | +0 / +0 / +0.90 | +0 / +0 / +3.90 | +0 / -1 / +10.00 | +1 / -1 / +13.20 |
| Carthage | 1 / 0 / 270.50 | +0 / +0 / +0.00 | +2 / +0 / -8.10 | +0 / +0 / +9.70 | +2 / +1 / -15.50 |
| Rome | 0 / 1 / 223.40 | +1 / +0 / +2.30 | +0 / +2 / -15.10 | +0 / +2 / -39.40 | +0 / +1 / +3.00 |
| Greece | 0 / 2 / 231.40 | +0 / +0 / +5.80 | +0 / -1 / +6.70 | +0 / -1 / +2.90 | +0 / -1 / -2.60 |
| Macedonia | 1 / 2 / 203.40 | +0 / +0 / +1.80 | +0 / +0 / +2.40 | -1 / +0 / -4.30 | -1 / +0 / -3.00 |
| Media | 0 / 4 / 126.10 | +0 / +0 / +0.00 | +0 / +2 / -0.80 | +0 / +0 / -2.00 | +0 / +1 / +4.40 |
| Armenia | 0 / 5 / 102.80 | +0 / +0 / +0.00 | +0 / -1 / +12.70 | +0 / +0 / -0.20 | +0 / -1 / +11.40 |
| Bithynia | 0 / 8 / 29.40 | +0 / +0 / +0.00 | +0 / +0 / +7.80 | +0 / +0 / -1.30 | +0 / +1 / -10.10 |
| Thracia | 0 / 5 / 129.50 | +0 / +0 / +4.50 | +0 / -1 / -10.30 | +0 / +0 / +6.30 | +0 / -2 / +6.90 |
| Numidia | 0 / 6 / 24.20 | +0 / +0 / +0.00 | +0 / +3 / -17.80 | +0 / +0 / +0.00 | +0 / +3 / -17.70 |


| Opening stratum | Pairs per comparison | fleets | tax | defence | combined |
|---|---|---|---|---|---|
| towns < 20 | 60 | +0 / +0 / +1.05 ± 0.79 | +0 / +3 / -1.00 ± 7.56 | -1 / +0 / -0.25 ± 2.38 | -1 / +2 / -1.35 ± 8.00 |
| towns >= 20 | 50 | +1 / +0 / +1.80 ± 1.23 | +2 / +1 / -2.52 ± 9.13 | +0 / +0 / -3.32 ± 5.54 | +4 / +0 / -0.08 ± 10.53 |
| cash < 1000 | 70 | +0 / +0 / +1.73 ± 0.91 | +0 / +2 / +0.10 ± 7.60 | -1 / -1 / +0.20 ± 2.16 | -1 / +1 / -1.53 ± 7.93 |
| cash >= 1000 | 40 | +1 / +0 / +0.80 ± 1.11 | +2 / +2 / -4.83 ± 9.04 | +0 / +1 / -4.88 ± 6.82 | +4 / +1 / +0.55 ± 11.17 |
| unity < 700 | 70 | +0 / +0 / +0.96 ± 0.63 | +0 / +3 / +1.79 ± 7.03 | +0 / -2 / +1.37 ± 1.99 | +2 / +2 / +0.01 ± 6.79 |
| unity >= 700 | 40 | +1 / +0 / +2.15 ± 1.59 | +2 / +1 / -7.78 ± 10.32 | -1 / +2 / -6.92 ± 6.92 | +1 / +0 / -2.15 ± 13.29 |

Opening cells give the same three differences, with a paired standard error for cities. The fixed strata overlap and reflect starting nation.

### First eligible situations

The standalone switches are compared where the control and candidate first agreed on the eligible turn, towns, treasury and unity.

| Arm | Control eligible games | Matches | Median turn / towns / cash / unity | Win flips gained / lost | Paired city change ± SE | Cities higher / lower / tied |
|---|---|---|---|---|---|---|
| fleets | 17 | 17 | 353.0 / 230.0 / 3,786.0 / 950.0 | 1 / 0 | +9.00 ± 4.18 | 11 / 4 / 2 |
| tax | 64 | 64 | 45.0 / 30.0 / -3,093.5 / 750.0 | 3 / 1 | -2.91 ± 10.04 | 26 / 30 / 8 |
| defence | 91 | 91 | 71.0 / 50.0 / -6,096.0 / 850.0 | 2 / 3 | -1.99 ± 3.42 | 13 / 16 / 62 |


| Arm | Subsequent behaviour on those matched starts | Control | Candidate |
|---|---|---|---|
| fleets | Construction passenger-turns / first boardings | 124 / 144 | 99 / 143 |
| tax | Towns stormed / defected | 3,436 / 384 | 3,203 / 249 |
| defence | Towns stormed / defected | 4,820 / 395 | 4,562 / 339 |

These behaviour counts use the full campaigns on those starts. The strategies can encounter different later opportunities.

## Confirmation

The [frozen confirmation plan](../../experiments/issue-17-confirmation.json) compares only fleets and the early-pay Guard control on the original reserve. Both profiles are identical to the development profiles.

The reserved 440 starts yielded **five new wins and zero lost wins**. Greece had two wins added, and Ptolemaic, Macedonia and Bithynia each added one. No nation had more lost seats in the aggregate. Ptolemaic finished 0.17 cities lower on average, the only national city decrease. Across all pairs the point estimate was positive, and the lab's reported lower bound was −0.20 cities. [Verified confirmation records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-17-confirmation/52417414772-1/fixed) · [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52417414772)

The first eligible records matched in both arms on all 69 relevant starts. The fleet profile placed 79 early orders in 68 games. The 371 starts without an eligible decision had identical terminal state hashes. The median first opportunity was round 334 with 222 towns and 950 unity, which describes where this fleet rule operated.

On the 69 matched starts, construction waits fell **429 to 413** passenger-turns and positioning waits fell **771 to 720**. Construction waiting fell in 23 pairs, rose in 23 and tied in 23, a change of **−0.23 ± 0.56** passenger-turns per matched start. Supply or repair waits rose by 258 across the full grid, and total observed waiting rose **11,549 to 11,661**. First boardings rose **537 to 590** on the matched starts, or **+0.77 ± 0.35** per start. Across both grids, the observed fleet counts include subsequent route choices and differing campaign lengths. The forecast of earlier fleet availability should therefore be evaluated with both passenger wait and observed use.

The analysis independently checked the full paired grid, policy receipts, terminal hashes and counts of replayed wins. All six archived files for each run match its Actions artifact byte for byte.

The grid contains **880 games** with **133 winning replays** across 441,315 verified steps.

| Arm | Wins | Near wins | Lost seats | Loss causes | Final cities | Paired city change ± SE | Win flips gained / lost | Campaign check |
|---|---|---|---|---|---|---|---|---|
| early-guard | 64 | 63 | 129 | Conquered 24, Unpaid 70, Unpopularity 35 | 186.41 | — | — | — |
| fleets | 69 | 63 | 127 | Conquered 24, Unpaid 70, Unpopularity 33 | 187.67 | +1.26 ± 0.69 | 5 / 0 | Pass |


| Arm | Cities at rounds 100 / 200 | Armies destroyed defending / attacking | Destroyed per 100 rounds | Towns stormed / defected / cascading |
|---|---|---|---|---|
| early-guard | 67.79 / 94.45 | 3,413 / 792 | 2.58 | 20,875 / 1,816 / 794 |
| fleets | 67.80 / 94.73 | 3,402 / 783 | 2.57 | 20,699 / 1,773 / 771 |

City snapshots carry early terminal counts forward. Cascade counts are included in defections. Each paired city error is one standard error.

### Decisions in play

| Arm | Decision | Enabled | Proposed | Eligible | Selected | Executed / games with execution | Mean forecast benefit / cost | Other observed dispositions |
|---|---|---|---|---|---|---|---|---|
| early-guard | fleet | No | 465 | 465 | 0 | 0 / 0 | — | same turn strait 1,998, idle fleet available 160 |
| early-guard | tax | No | 5,088 | 3,143 | 0 | 0 / 0 | — | debt reserve 5,156 |
| early-guard | defence | No | 13,110 | 3,096 | 0 | 0 / 0 | — | — |
| fleets | fleet | Yes | 81 | 81 | 81 | 79 / 68 | 1.73 / 0.20 | changed situation 2, same turn strait 1,976, idle fleet available 136 |
| fleets | tax | No | 5,069 | 3,142 | 0 | 0 / 0 | — | debt reserve 5,149 |
| fleets | defence | No | 12,970 | 3,010 | 0 | 0 / 0 | — | — |

A tax execution is an accepted cut from the current rate. A hold at 10% appears separately. Forecast means are in estimated cities per selected proposal.

### Fleet milestones and passenger waits

| Arm | Ordered | Completed | First eligible passenger | Ready at port | First boarding | Gone before boarding | Gone after boarding | Orders with no observed boarding |
|---|---|---|---|---|---|---|---|---|
| early-guard | 4148 | 4013 | 3849 | 3577 | 2209 | 1471 | 1871 | 1939 |
| fleets | 4188 | 4050 | 3877 | 3607 | 2262 | 1454 | 1912 | 1926 |


| Arm | Mean order-to-milestone rounds in the same order | Construction waits | Position waits | Supply or repair waits | Other waits |
|---|---|---|---|---|---|
| early-guard | 12.00 / 10.04 / 14.41 / 27.34 | 1765 | 2317 | 6371 | 1096 |
| fleets | 12.00 / 10.19 / 14.36 / 27.73 | 1749 | 2266 | 6629 | 1017 |

Each elapsed mean uses only fleets with that observed milestone. The passenger counts are observations of turns at the loading shore, with at most one reason per passenger per turn.

### Nations and opening position

Each nation cell gives changes in wins, lost seats and final cities, in that order. A positive lost-seat change means more collapses.

| Nation | Control | fleets |
|---|---|---|
| Ptolemaic | 29 / 1 / 326.70 | +1 / +0 / -0.17 |
| Seleucid | 20 / 0 / 325.65 | +0 / +0 / +0.07 |
| Carthage | 12 / 0 / 289.00 | +0 / +0 / +0.00 |
| Rome | 1 / 6 / 218.75 | +0 / +0 / +3.38 |
| Greece | 2 / 4 / 268.20 | +2 / +0 / +3.00 |
| Macedonia | 0 / 11 / 170.03 | +1 / -1 / +1.23 |
| Media | 0 / 8 / 170.43 | +0 / +0 / +0.00 |
| Armenia | 0 / 27 / 60.48 | +0 / +0 / +0.05 |
| Bithynia | 0 / 20 / 84.17 | +1 / +0 / +3.80 |
| Thracia | 0 / 16 / 130.35 | +0 / -1 / +2.50 |
| Numidia | 0 / 36 / 6.75 | +0 / +0 / +0.00 |


| Opening stratum | Pairs per comparison | fleets |
|---|---|---|
| towns < 20 | 240 | +2 / -2 / +1.26 ± 0.99 |
| towns >= 20 | 200 | +3 / +0 / +1.25 ± 0.96 |
| cash < 1000 | 280 | +4 / -2 / +1.51 ± 1.00 |
| cash >= 1000 | 160 | +1 / +0 / +0.82 ± 0.72 |
| unity < 700 | 280 | +4 / +0 / +0.96 ± 0.77 |
| unity >= 700 | 160 | +1 / -2 / +1.77 ± 1.34 |

Opening cells give the same three differences, with a paired standard error for cities. The fixed strata overlap and reflect starting nation.

### First eligible situations

The standalone switches are compared where the control and candidate first agreed on the eligible turn, towns, treasury and unity.

| Arm | Control eligible games | Matches | Median turn / towns / cash / unity | Win flips gained / lost | Paired city change ± SE | Cities higher / lower / tied |
|---|---|---|---|---|---|---|
| fleets | 69 | 69 | 334.0 / 222.0 / 4,361.0 / 950.0 | 5 / 0 | +8.03 ± 4.34 | 30 / 21 / 18 |


| Arm | Subsequent behaviour on those matched starts | Control | Candidate |
|---|---|---|---|
| fleets | Construction passenger-turns / first boardings | 429 / 537 | 413 / 590 |

These behaviour counts use the full campaigns on those starts. The strategies can encounter different later opportunities.
