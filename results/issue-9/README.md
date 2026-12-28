# Issue #9 · Recovery for threatened field armies

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/9) · [Frozen plan](../../experiments/issue-9.json) · [Guard replication](../issue-6/README.md) · [Recruitment trial](../issue-7/README.md)

## Plan before play

Compare full Guard with the same policy plus a recovery decision for ordinary marching armies. Keep current standing recruitment, standard mercenary hiring, local treasury payments and all three Guard switches in both arms. Reserve a fixed grid of 40 fresh seed pairs for each of the 11 nations, for 880 campaigns. Use the same pinned remake, human seat, player information, Focus v3, formula for combat between other nations and repeated interrupted turns. Replay every win. The frozen plan has SHA-256 `d33336efab27e597dead98c8b46d249c8799bebcc053f6600750e4a467d8d320`.

The native Strategist can approach an ally in danger and merge on a later pass. The candidate can complete a merge during the same marching decision or go to a safe tile beside an owned town for standard hiring. Start only when an army has a dangerous, visible, hostile opponent within the usual 11-tile limit according to the existing defensive forecast. It considers roster composition, troop count, unit quality and morale. Evaluate recovery after an acceptable native field strike has had its chance. Recruiters, ferry parties and capital-strike parties use their existing logic.

Prefer a legal same-turn merge within both army caps with a friendly partner that has already acted or has no moves left. Check the combined roster against visible hostiles near the destination. A join spends the partner's remaining moves. Otherwise use a reachable safe tile beside an owned town with an affordable eligible mercenary and enough prospective supply. Use the same supply and hiring routine at the destination. If neither recovery is available, proceed with the ordinary March decision. No forced recovery hold extends into the next turn.

## Decision and measurements

Predict fewer field armies destroyed per 100 played campaign rounds, with a similar or better campaign outcome. Apply [the lab rule](../../RULES.md) to verified wins, lost seats and mean final cities. Report near wins, paired city difference, results by nation, rounds 100 and 200 city counts, offensive and defensive destruction, and causes of seat loss. Terminal city counts carry forward for early endings.

Count threatened March decisions and observable merge or refit options in both arms. A forecast-only threat is a dangerous matchup where no dangerous opponent clears the native raw field-strength comparison. It is a proxy for the value of the full forecast, which includes several factors besides composition. Count accepted merges and refits and moves that failed to produce a hire. Follow the surviving army ID after each intervention. Report whether it is visible on land at its next observed turn end and whether it pursues a target or participates in an attack, siege or bombardment within three turns. These follow-ups describe treated actions. An absent ID could have embarked, been merged again or been destroyed. Finishing the campaign can end observation.

## Verified result

**Recovery passed the aggregate campaign check. Keep it experimental pending a fresh Seleucid comparison.** Across all nations, field destructions per 100 rounds fell 5.3%, seats lost fell from 139 to 131, and wins rose from 45 to 46. Seleucid won 8 of 40 with recovery and 19 with full Guard alone. It also lost more armies in both offensive and defensive field battles.

The published grid matches all 880 nation, seed and arm combinations. All 91 wins replayed successfully over 304,077 steps. The six published files match the collected Actions artifact byte for byte. The run used lab commit `34f310d8a646dda178bb9ba646e82af6c65cd340` and remake commit `5d153a74391c5d6099d90db4b591c0542db7ad42`. The resolved profiles differ only in `recoverFieldArmies`. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52252729540) · [Permanent tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-9/52252729540-1/fixed)

| Outcome | Full Guard | Full Guard with recovery |
|---|---:|---:|
| Wins / near wins / lost seats | 45 / 44 / 139 | 46 / 55 / 131 |
| Mean final cities | 174.63 | 182.86 |
| Mean cities at rounds 100 / 200 | 66.48 / 90.53 | 65.92 / 93.00 |
| Field armies destroyed defending / attacking | 3,148 / 702 | 2,948 / 715 |
| Field armies destroyed per 100 rounds | 2.343 | 2.220 |
| Campaign rounds | 164,294 | 165,028 |
| Field casualties | 367,777,461 | 369,905,710 |
| Men lost to desertion | 224,429,840 | 231,380,716 |
| Seat losses due to conquest / unpopularity / unpaid troops | 29 / 44 / 66 | 29 / 42 / 60 |

The paired city difference was **+8.24 ± 3.62** (one standard error). Recovery led in 183 pairs, trailed in 165 and tied in 92. It added 20 wins and gave up 19, with 26 shared wins and 375 shared non-wins. Recovery alone lost its seat in 39 pairs, and full Guard alone lost its seat in 47. The lower bound reported by the lab is +0.59 cities.

### Recovery decisions

| Observation | Full Guard | Full Guard with recovery |
|---|---:|---:|
| Threatened March decisions | 67,142 | 63,454 |
| Threats identified by the forecast only | 214 | 237 |
| Same-turn merge options | 6,154 | 4,855 |
| Same-turn refit options after checking for a merge | 554 | 512 |
| Accepted merges / refused attempts | — | 4,591 / 264 |
| Successful refits | — | 512 |
| Interventions with a later observed turn | — | 5,094 |
| Surviving ID visible on land at next observed turn end | — | 5,025 |
| Mission activity within three turns of intervention | — | 4,551 |

The intervention mainly worked through merging. Every selected refit completed a hire. Mission activity is a count of follow-ups after intervention. Some follow-ups ended with the campaign or a change of army ID. The two arms follow different campaign paths once an intervention occurs, so the numbers of opportunities are descriptive. Armies appearing in several follow-ups can contribute more than once. Total field casualties and desertions increased even though fewer whole armies were destroyed.

### Nation review

Each row covers 40 pairs. Changes in cities and army destruction are recovery minus full Guard, with the two rates shown in arm order.

| Nation | Wins, Guard → recovery | Lost seats, Guard → recovery | Final city difference | Armies destroyed per 100 rounds, Guard → recovery |
|---|---:|---:|---:|---:|
| Ptolemaic | 17 → 25 | 0 → 0 | +8.33 | 2.03 → 1.93 |
| Seleucid | 19 → 8 | 1 → 2 | −14.28 | 1.94 → 2.13 |
| Carthage | 9 → 10 | 0 → 1 | +1.05 | 2.68 → 2.60 |
| Rome | 0 → 0 | 6 → 9 | +5.75 | 2.54 → 2.27 |
| Greece | 0 → 2 | 3 → 2 | +3.15 | 2.61 → 2.21 |
| Macedonia | 0 → 0 | 14 → 12 | +10.83 | 2.32 → 2.24 |
| Media | 0 → 1 | 8 → 5 | +14.10 | 2.59 → 2.37 |
| Armenia | 0 → 0 | 28 → 27 | +2.08 | 2.16 → 1.84 |
| Bithynia | 0 → 0 | 23 → 19 | +31.48 | 2.23 → 2.03 |
| Thracia | 0 → 0 | 21 → 17 | +27.60 | 2.37 → 2.47 |
| Numidia | 0 → 0 | 35 → 37 | +0.53 | 1.76 → 1.67 |

Seleucid gave up 16 paired wins and gained five. Its paired city change was −14.28 ± 5.55. It produced 20 near wins with recovery versus 15 with full Guard. The harm warrants a fresh check and a review of the lost wins for merges that interrupted useful work. This comparison combines the merge and refit choices, so it leaves their individual effects open. [Lab decision rule](../../RULES.md)
