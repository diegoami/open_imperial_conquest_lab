# Issue 23 · Getting an army to the far shore

[Request](https://github.com/diegoami/open_imperial_conquest_lab/issues/23) · [Development](development.json) · [Reserved confirmation](confirmation.json)

Before scoring, reserve six development and forty disjoint confirmation starts per nation. Test #15 early Guard, #17 fleet preparation and rendezvous on each. All other decisions keep their #15 settings. No live changes. Prediction and counterexample are in each plan.

## Frozen measures

At the ferry phase after ordinary route planning and before any assignment, take the first eligible passenger per viable long route, including the projected departure window identified by #17 before its idle fleet veto. Require a wanted destination, reachable shore, available landing and enemy town, and exclude staging, hiring, strike, reserved and threatened parties. For projected routes use the nearest eligible stack on the source shore. Count once per army and directed shore pair, with at most one open trip per army. No ship ownership or eventual order required. This is a common pre-action rule on each arm's own trajectory. Later opportunities can differ. Report denominators and a matched first-opportunity sensitivity check.

Success is an accepted disembarkation of that army on the intended landmass within 20 elapsed rounds inclusive (12 to build plus eight for movement and loading). Count late, abandoned and still open trips as failures. Count a captured objective before departure, lost army or wrong destination as abandonment. Continue following a boarded party even if its town falls. Report elapsed rounds among landings and capped time assigning all failures 21. Count unboarded waits at the loading shore by primary blocker per turn and direct treasury spending on orders, fleet supply and repairs. Report wins, 300–333 at deadline, lost seats and final cities including losses by nation. Replay all wins.

## Decision

Advance unchanged only with complete verified development, an actual policy intervention, a higher pooled on-time share than current, at least as many wins, no more lost seats and no fewer total cities. #17 is a diagnostic benchmark. Repeat the same check on confirmation and review national harm before recommending adoption. No minimum gain required. Use only development to choose a follow-up if it fails.

### Policy frozen for development

Use #17's pre-veto departure forecast and ordinary routes. Estimate boarding readiness from visible march cost with one move left, current moves and eight moves per future round. Compare unassigned, empty ships with enough slots for the first load (500 men per ship, up to 100 ships), builds with a known town and visible order age, and a free connected yard. Estimate 24 lane cost per empty round, 16 loaded, a round for necessary local service, and 12 rounds to launch. Exclude an out-of-stores or damaged reuse option far from home support. Compare with postponing a build until release or two rounds, whichever is later, and a loaded shuttle's estimated return. Require two rounds saved against both reuse and waiting, arrival before 480 and budget for ten per ship plus three upkeep with the existing reserve and negative income allowance. Advance orders also protect 4,000 spare. Keep straits, strike missions, Guard, assembly, splitting, approach and legal orders. Check demand each turn, release obsolete advance bookings, retain loaded ships. The triggering army gets priority behind split followers. Timing is estimated, not a guarantee of open berths or refits.

One wait reason per unboarded passenger adjacent to its boarding point at turn end. Use unassigned, construction, occupied, repair (below 85), supply (under one round), positioning and other in that order. Spending counts accepted orders, repairs and supply by treasury delta. Exclude recurring upkeep from direct spending.

## Development results

**Passenger matching passed the campaign check and failed the landing check.** The 66 starts across 11 nations produced 198 complete games. All 34 wins replayed successfully over 109,756 verified steps. The 440 confirmation starts remain unused. [Permanent development records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-23/52486957236-1/fixed) · [Action run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52486957236)

| Arm | Wins | Near wins | Lost seats | Final cities | Paired city change ± SE | Wins gained / lost | Campaign check |
|---|---:|---:|---:|---:|---:|---:|---|
| early-guard | 11 | 4 | 20 | 186.85 | — | — | — |
| fleets | 11 | 5 | 20 | 186.62 | -0.23 ± 1.82 | 1 / 1 | Lower mean cities |
| rendezvous | 12 | 6 | 18 | 189.68 | +2.83 ± 2.30 | 2 / 1 | Pass |

| Arm | On time / opportunities | On-time share | Landed late | Abandoned | Open at end | Rounds among completed | Capped rounds |
|---|---:|---:|---:|---:|---:|---:|---:|
| early-guard | 114 / 366 | 31.1% | 25 | 201 | 26 | 15.72 | 17.60 |
| fleets | 98 / 346 | 28.3% | 31 | 181 | 36 | 16.09 | 17.63 |
| rendezvous | 90 / 353 | 25.5% | 24 | 202 | 37 | 13.43 | 17.62 |

Passenger matching completed fewer crossings within 20 rounds even though its completed trips were faster on average. Counting failures as 21 rounds brings the capped mean back to essentially the control's level. On the 31 starts with a matching first opportunity, both arms landed on time six times. The early-fleet benchmark matched on 32 starts, with six on-time landings in each arm. The pooled rate follows the frozen rule and combines opportunities that can change after the strategies diverge. The first-opportunity comparison is a small sensitivity check.

| Arm | Waits at loading shore | Repair | Supply | Position | Construction | No fleet assigned | Occupied | Other | Build, supply and repair debits |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| early-guard | 495 | 139 | 193 | 24 | 11 | 1 | 0 | 127 | 710,711 |
| fleets | 527 | 130 | 189 | 34 | 41 | 4 | 2 | 127 | 698,685 |
| rendezvous | 646 | 171 | 192 | 47 | 32 | 24 | 1 | 179 | 663,117 |

The candidate recorded 94 builds, 77 reuses, 90 decisions to wait and 22 replans. These counts track policy dispositions and may repeat within a campaign. The reduction in direct fleet expenses came mainly from orders. Wait counts rose by 151 passenger-turns across the development grid. They include subsequent decisions and changed campaign trajectories. The largest categories in the candidate were supply, other and repair.

### By nation

Each cell gives wins, lost seats, mean final cities and on-time landings over observed opportunities, in that order.

| Nation | Early Guard | Early fleets | Passenger matching |
|---|---:|---:|---:|
| Ptolemaic | 4 / 1 / 320.17 / 20 of 70 | 5 / 1 / 321.50 / 9 of 51 | 4 / 0 / 326.17 / 5 of 63 |
| Seleucid | 5 / 0 / 332.67 / 27 of 85 | 5 / 0 / 332.67 / 22 of 78 | 5 / 0 / 330.67 / 21 of 79 |
| Carthage | 1 / 0 / 245.17 / 2 of 14 | 1 / 0 / 244.83 / 2 of 13 | 1 / 0 / 245.50 / 1 of 8 |
| Rome | 0 / 2 / 198.33 / 6 of 23 | 0 / 3 / 185.33 / 10 of 27 | 1 / 2 / 208.83 / 19 of 57 |
| Greece | 1 / 0 / 283.83 / 29 of 83 | 0 / 0 / 280.17 / 27 of 88 | 1 / 0 / 278.67 / 17 of 60 |
| Macedonia | 0 / 2 / 209.00 / 29 of 73 | 0 / 1 / 219.83 / 28 of 74 | 0 / 1 / 225.00 / 26 of 73 |
| Media | 0 / 1 / 188.33 / 1 of 12 | 0 / 1 / 190.67 / 0 of 13 | 0 / 1 / 190.17 / 1 of 10 |
| Armenia | 0 / 3 / 72.00 / 0 of 0 | 0 / 3 / 72.00 / 0 of 0 | 0 / 3 / 72.00 / 0 of 0 |
| Bithynia | 0 / 3 / 73.83 / 0 of 3 | 0 / 3 / 73.67 / 0 of 1 | 0 / 3 / 78.33 / 0 of 1 |
| Thracia | 0 / 2 / 126.67 / 0 of 3 | 0 / 2 / 126.83 / 0 of 1 | 0 / 2 / 125.83 / 0 of 2 |
| Numidia | 0 / 6 / 5.33 / 0 of 0 | 0 / 6 / 5.33 / 0 of 0 | 0 / 6 / 5.33 / 0 of 0 |

The archived tables match the Actions artifact byte for byte. The audit verified the exact plan, all 198 cells, the policy receipts, each winning replay count and the reported campaign verdict.

Keep passenger matching experimental. A narrower test can isolate servicing for a fleet already assigned to a route, using the same pre-assignment opportunity definition and keeping construction and routing fixed.

### Detailed wait, cost and timing data

[Full tables by nation including wait causes, expenditure and paired changes](development.md) · [Analysis script](analyse.py)

Projected demand was particularly unreliable. Among opportunities with positive release delay, current landed 0/39 on time, #17 landed 1/28 and rendezvous 0/27. Even excluding those opportunities, current led 114/327 to 90/326. Loss of the named army includes merges, and a town taken by another army can cancel the need to travel. These counts measure delivery of the original request, not the military value of cancelling it.

To regenerate, fetch the results branch and run from the lab root.

```sh
git show origin/results:runs/issue-23/52486957236-1/fixed/results.jsonl > /tmp/issue23.jsonl
python results/issue-23/analyse.py development /tmp/issue23.jsonl
```
