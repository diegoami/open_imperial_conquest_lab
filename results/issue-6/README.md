# Which parts of Guard save armies?

[Issue 6](https://github.com/diegoami/open_imperial_conquest_lab/issues/6) · [Frozen grid](../../experiments/issue-6.json) · [Previous trial](../issue-4/README.md)

## Plan before play

In issue 4, local payments lost 2,887 armies in field battles and Guard lost 2,491, counting both sides of the initiative. Guard saved 396 armies in total despite 52 extra losses on attack. A protection rule is useful if it avoids unnecessary destruction while maintaining campaign results. The owner prefers Guard when campaign results hold up.

Run a fixed replication of Guard versus local payments. Use 40 new seeds each for Media, Seleucid, Ptolemaic, Carthage, Rome and Macedonia. Each nation and seed plays all eight combinations of the switches below, for 1,920 campaigns. Keep the same engine, activation thresholds, town-only payments, human-equivalent privileges, player reports, Focus v3, formula for other nations and repeated interrupted turns as issue 4. No tuning on this grid.

* **Recruiter protection** can interrupt a threatened party hiring mercenaries.
* **Ferry protection** can interrupt exposed armies assigned to a crossing.
* **Siege projection** can veto a position based on the projected army after the siege.

Local has all three off. Guard has all three on. Missions enables both forms of mission protection. Each other arm is named after its enabled switches. Immediate joining and counterattack settings are identical whenever a mission is interrupted.

## Decision and measurements

The primary comparison is full Guard versus local. Predict fewer armies destroyed per 100 campaign rounds across attacks and defences combined. Divide the total losses by total rounds and multiply by 100. Also report raw totals and field casualties. This counts destruction in field battles and excludes desertion, mergers and naval losses. Verify the complete grid, all wins from orders, and the player-information profile before any verdict.

Apply [the lab rule](../../RULES.md) to wins, lost seats and mean cities. Prefer better preservation when campaign results hold. Review near wins, offensive losses and nation-level harm, with particular attention to Rome and Media. The observed preference does not waive the campaign check. No automatic live promotion.

Estimate each switch's effect by comparing on and off at fixed values of the other two, averaging within nation-seed first. Report all two- and three-switch interactions using the sign-product contrasts, with one standard error over the 240 matched observations. The six partial policies are diagnostic. Confirm any newly selected combination on fresh seeds before adopting it.

Predict that mission protection reduces losses and siege caution can delay expansion. Check mission interventions and siege vetoes, city counts at rounds 100 and 200 with terminal counts carried forward, and unpopularity, debt and conquest. Count forced captures and defections throughout all campaigns. A cascade is a subset of defections. Failure to intervene in a safe situation is appropriate. A surviving army that repeatedly abandons safe objectives at a campaign cost fails review.

## Verified fixed replication

**Prefer full Guard for preservation.** It passed all three campaign checks and reduced destruction on both attack and defence. Recruiter protection accounted for the largest reduction. Keep Macedonia under review. This supports the behavioural choice without establishing greater playing strength. No live change is authorized.

[Actions run 52199874282](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52199874282) · [Published fixed tables](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-6/52199874282-1/fixed) · [Campaign records](https://github.com/diegoami/open_imperial_conquest_lab/blob/results/runs/issue-6/52199874282-1/fixed/results.jsonl) · [Decision](https://github.com/diegoami/open_imperial_conquest_lab/blob/results/runs/issue-6/52199874282-1/fixed/decision.json)

All 16 workers, collection and publication succeeded on the main push at [f537918](https://github.com/diegoami/open_imperial_conquest_lab/commit/f5379181929cd08581ceee6b0c4bcf12e453f056). The published lab revision and plan match the frozen files. The plan uses player information and engine `5d153a74391c5d6099d90db4b591c0542db7ad42`. All 1,920 distinct nation, seed and arm combinations match the planned grid and switches, with terminal hashes and a common build stamp. All 314 wins have verified replays totalling 1,045,611 steps.

### Guard versus local payments

| Measure | Local | Guard |
|---|---:|---:|
| Campaign rounds | 105,238 | 104,154 |
| Destroyed on defence (per 100 rounds) | 2,655 (2.523) | 2,074 (1.991) |
| Destroyed attacking (per 100 rounds) | 466 (0.443) | 427 (0.410) |
| Combined (per 100 rounds) | 3,121 (2.966) | 2,501 (2.401) |
| Field casualties | 257,540,656 | 253,576,388 |
| Desertions | 170,380,498 | 186,945,802 |
| Wins / near wins / lost seats | 35 / 48 / 32 | 47 / 38 / 31 |
| Seat losses from unpaid troops / unpopularity / conquest | 12 / 19 / 1 | 12 / 16 / 3 |
| Mean cities at 100 / 200 / finish | 92.59 / 122.63 / 231.31 | 94.47 / 124.35 / 238.74 |
| Stormed / defected / cascade subset | 12,144 / 768 / 375 | 12,742 / 644 / 379 |

Guard lost 620 fewer field armies, 581 on defence and 39 attacking. The combined rate fell 19.0%. Field casualties fell by 3.96 million while desertions rose by 16.57 million, so the result is specific to field preservation. Guard gained 34 wins and gave up 22, with 13 shared wins and 171 shared non-wins. Mean final cities rose 7.43. The lower bound in the paired decision is −2.41 cities.

Guard logged 2,482 recruiter and 1,484 ferry interventions, including 2,118 and 1,312 escape records respectively, plus 9,072 siege vetoes. Counts include refused attempts. Fewer losses, more stormed cities and higher early city means argue against a general retreat from objectives. The published counters cannot establish whether every safe party continued or each safe siege proceeded.

### Nation review

Each row covers 40 pairs. Differences are Guard minus local.

| Nation | Wins gained / given up | Seat change | Final city change | Combined rate, local → Guard |
|---|---:|---:|---:|---:|
| Media | 0 / 1 | −3 | +18.10 | 3.115 → 2.706 |
| Seleucid | 15 / 7 | +1 | +12.55 | 2.456 → 1.831 |
| Ptolemaic | 12 / 9 | +1 | +2.68 | 2.392 → 1.974 |
| Carthage | 6 / 5 | −1 | +20.05 | 3.409 → 2.920 |
| Rome | 1 / 0 | −1 | +6.45 | 3.501 → 2.582 |
| Macedonia | 0 / 0 | +2 | −15.25 | 2.946 → 2.389 |

Rome saved 172 armies despite trailing by 0.85 and 1.95 cities at rounds 100 and 200. Near wins fell from three to zero. The earlier final-city decline reversed. Media saved 53 armies, led by 7.93 and 14.15 cities early and cut defections from 299 to 199. It again gave up one win, this time the only local win. Its city decline from issue 4 also reversed.

Macedonia lost 19 seats versus 17, including three conquests versus one. This reverses the previous five-seat improvement and 19.08-city gain. Check this risk on fresh pairs before drawing a nation-specific conclusion. Carthage lost eight more armies attacking despite lower combined destruction.

### Which switches helped?

Recomputing the seven sign contrasts from the records gives the following changes in destroyed armies per campaign, with one paired standard error. The [fixed tables](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-6/52199874282-1/fixed#guard-effects) also give all pace, city, win and seat contrasts.

| Contrast | Destroyed |
|---|---:|
| protectRecruiters | -1.92 ± 0.24 |
| protectFerries | -0.54 ± 0.15 |
| siegeProjection | +0.05 ± 0.18 |
| protectRecruiters × protectFerries | -0.09 ± 0.13 |
| protectRecruiters × siegeProjection | -0.24 ± 0.18 |
| protectFerries × siegeProjection | +0.04 ± 0.11 |
| protectRecruiters × protectFerries × siegeProjection | -0.17 ± 0.10 |
| Arm | Prior forecast |
|---|---|
| local | 0% to 55% |
| local | 55% to 80% |
| local | 80% to 100% |
| hire | 0% to 55% |
| hire | 55% to 80% |
| hire | 80% to 100% |
| ferry | 0% to 55% |
| ferry | 55% to 80% |
| ferry | 80% to 100% |
| missions | 0% to 55% |
| missions | 55% to 80% |
| missions | 80% to 100% |
| siege | 0% to 55% |
| siege | 55% to 80% |
| siege | 80% to 100% |
| hire-siege | 0% to 55% |
| hire-siege | 55% to 80% |
| hire-siege | 80% to 100% |
| ferry-siege | 0% to 55% |
| ferry-siege | 55% to 80% |
| ferry-siege | 80% to 100% |
| guard | 0% to 55% |
| guard | 55% to 80% |
| guard | 80% to 100% |

Recruiter protection gave the clearest saving, followed by ferry protection. Siege projection alone showed little average effect. Its interaction with recruiter protection added 1.05 ± 0.34 cities at round 100, fading by round 200. The destruction interactions were small relative to the recruiter effect. With both mission protections active, adding siege projection moved destruction from 2.463 to 2.401 per 100 rounds and wins from 42 to 47. Retain the preselected full combination. Any replacement needs fresh confirmation.
