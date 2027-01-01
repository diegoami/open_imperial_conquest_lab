# Scored Classical campaigns

The Lab used Classical Faithful with formula battles between computer-controlled sides, player information, Focus v3 for the Strategists, automatic computer peace, and repeated interrupted turns. The [frozen Lab revision](https://github.com/diegoami/open_imperial_conquest_lab/tree/d1810a597272a36d2e2f05e752ba3f620b6fef77) pins remake [cc7f725a](https://github.com/diegoami/imperial_conquest_2/tree/cc7f725a08ce5b406eb6f3e7921d62280b824def) and data tree `f62722c4694f34f1ebc7cfec7dfc9790c4286e0a`. Each campaign was re-simulated from its recorded orders with a state hash checked on every seat step. The permanent tables include opening wars, configuration, final and peak towns, loss cause, and alliance breaks.

## Survival pilot and confirmation

The [survival plan](../../experiments/classical-survival.json) completed 24 pilot games on eight development starts and 32 confirmation games on 16 reserved starts. All 56 campaigns replayed across 95,778 seat steps. The registered survival profile qualified for confirmation after the pilot and passed the confirmation non-regression gate. The guarded arm was a pilot diagnostic. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/53192203911) · [Pilot receipts](https://github.com/diegoami/open_imperial_conquest_lab/tree/2230a2879085e4d805b4ee13fd84380dd130e1e2/runs/classical-survival/53192203911-1/pilot) · [Confirmation receipts](https://github.com/diegoami/open_imperial_conquest_lab/tree/2230a2879085e4d805b4ee13fd84380dd130e1e2/runs/classical-survival/53192203911-1/confirm)

| Phase | Profile | Games | Wins | Near wins | Lost seats | Mean final towns | Mean survival turn |
|---|---|---:|---:|---:|---:|---:|---:|
| Pilot | Standard | 8 | 0 | 0 | 7 | 24.50 | 109.88 |
| Pilot | Guarded | 8 | 0 | 0 | 7 | 24.75 | 123.25 |
| Pilot | Survival | 8 | 0 | 0 | 6 | 46.88 | 228.88 |
| Confirmation | Standard | 16 | 0 | 0 | 16 | 7.81 | 81.50 |
| Confirmation | Survival | 16 | 0 | 0 | 14 | 23.94 | 141.56 |

Near wins count deadline finishes with 300 to 333 towns. A lost seat's town count is recorded at loss and included in the means.

- In the pilot, survival finished with more towns on two seeds, fewer on two, and the same number on four. Galatia kept its seat with 140 towns after standard planning led to a payroll deposition. Thracia improved from 159 to 235 towns at the deadline. Dacia fell 31 turns sooner.
- On confirmation, survival finished with more towns on five seeds, fewer on eight, and the same number on three. It lasted longer on nine seeds, fell sooner on six, and finished on the same turn on one. Its mean increased by 16.13 towns, driven by Armenia's 197-town deadline on `73612001` and Thracia's 137-town deadline on `73612016`. Standard planning lost both seats. On the other 14 starts the combined town difference was −68.
- Before turn 26, survival submitted four siege orders and 56 standing recruitment orders in the pilot, compared with 18 and 79 for standard. The confirmation counts were 11 and 92 for survival, compared with 33 and 134 for standard. The only two opening alliance proposals came from Illyria under survival in confirmation. Its two outcomes were mixed. These are attempts, which include refused orders. The trial bundles several settings, so the aggregate improvement cannot be attributed to one of them.

| Civilization | Pilot town difference | Confirmation town differences | Best verified standard-rules start |
|---|---:|---|---|
| Armenia | −7 | +189, −9 | `73612001`, survival, deadline with 197 towns and peak 202 |
| Dacia | 0 | +6, +8 | `73612003`, standard, conquered by Gaul at turn 98 with peak 11 |
| Galatia | +134 | −1, 0 | `60182`, survival, deadline with 140 towns and peak 140 |
| Illyria | 0 | −14, +7 | `73612007`, standard, unpaid at turn 119 with 14 towns and peak 25 |
| Gaul | −24 | −21, −13 | `73612009`, survival, conquered by Macedonia at turn 219 with peak 28 |
| Celtiberia | 0 | −14, −2 | `60407`, survival, conquered by Rome at turn 257 with peak 20 |
| Numidia | 0 | 0, 0 | `60604`, survival, conquered by Carthage at turn 293 with peak 14 |
| Thracia | +76 | −15, +137 | `60406`, survival, deadline with 235 towns and peak 236 |

Differences are survival minus standard, in the order of the plan's seeds. The Watch selection favors keeping the seat, then final towns among surviving campaigns and later turns among lost campaigns. The catalogue keeps the historical replays under their own rules. No standard-rules campaign in the survival plan won. Keep standard planning as the default. The survival profile earned several Watch starts, with gains concentrated on a few seeds and mixed outcomes elsewhere.

## Matched two-seat comparisons

The [two-seat plan](../../experiments/classical-pairs.json) completed 18 games across six matched starts. Each start used the same survival profile with normal diplomacy, with Joint alliance, and with an AI-led ally as a solo control. The games replayed across 58,571 seat steps. The fixed plan had no confirmation phase. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/53193166214) · [Permanent two-seat receipts](https://github.com/diegoami/open_imperial_conquest_lab/tree/474b6edc611de5c172fa5a1446bc140f92f036c6/runs/classical-pairs/53193166214-1/fixed)

| Arm | Games | Wins by player seats | Player seats lost | Player seats at deadline | Mean first-seat final towns | Mean combined final towns |
|---|---:|---:|---:|---:|---:|---:|
| Normal diplomacy | 6 | 0 | 6 | 6 | 25.50 | 117.00 |
| Joint alliance | 6 | 0 | 7 | 5 | 10.83 | 78.00 |
| AI-led ally | 6 | 0 | 6 | 0 | 3.50 | — |

The first-seat gate failed for Joint alliance on mean final towns, down 14.67. Both seats reached the deadline on two joint starts and one normal start. Normal diplomacy had the larger total across both seats and one fewer player seat loss overall. No active joint pact broke while both seats were under player control. Five normal alliances broke before either seat fell. Keep Joint alliance as an optional preset.

Each table cell gives the ending and turn, then final/peak towns. Alliance breaks are listed for normal, joint, and solo in that order. The solo result measures only the controlled seat.

| Pair and seed | First seat, normal → joint | Second seat, normal → joint | Solo first seat | Alliance breaks |
|---|---|---|---|---|
| Dacia–Thracia `73611001` | Conquered by Thracia 210, 0/11 → conquered by Greece 112, 0/11 | Deadline 480, 93/93 → conquered by Illyria 374, 0/30 | Conquered by Gaul 85, 0/9 | 193 / 112 / 85 |
| Dacia–Thracia `73611002` | Unpaid 120, 12/15 → conquered by Greece 86, 0/9 | Conquered by Macedonia 79, 0/13 → unpaid 141, 6/30 | Unpaid 54, 8/9 | 79 / 86 / 49 |
| Galatia–Bithynia `73611003` | Deadline 480, 14/40 → conquered by the Seleucids 40, 0/9 | Deadline 480, 28/42 → conquered by the Seleucids 123, 0/13 | Conquered by the Seleucids 33, 0/9 | 5 / 40 / 27 |
| Galatia–Bithynia `73611004` | Conquered by the Seleucids 69, 0/9 → same | Deadline 480, 178/178 → same | Conquered by the Seleucids 20, 0/9 | 67 / 69 / 17 |
| Illyria–Greece `73611005` | Deadline 480, 127/127 → deadline 480, 39/39 | Unpopularity 57, 12/23 → deadline 480, 100/100 | Conquered by Macedonia 50, 0/12 | 31 / none / 27 |
| Illyria–Greece `73611006` | Conquered by Greece 35, 0/10 → deadline 480, 26/27 | Deadline 480, 238/248 → deadline 480, 119/119 | Unpaid 112, 13/34 | 27 / none / 37 |

- **Illyria–Greece** reached the deadline with both seats on both joint seeds. One seat fell on each normal seed. Combined final towns tied on `73611005` and fell from 238 to 145 on `73611006`.
- **Dacia–Thracia** lost both seats under Joint alliance on both seeds. Dacia fell earlier on both. Thracia lasted longer on `73611002`, then fell to unpaid upkeep.
- **Galatia–Bithynia** lost the two deadline finishes on `73611003` and matched both endings on `73611004`. On the first seed, Bithynia submitted a peace acceptance in both arms. The normal alliance broke at turn 5, while the joint pact held until Galatia fell at turn 40.

The scored selection confirms the three joint menu seeds previously found in gameplay checks. Dacia–Thracia uses `73611001`, Galatia–Bithynia uses `73611004`, and Illyria–Greece uses `73611005`. The selection ranks wins, surviving seats, the first loss turn, and final towns of the first seat and pair.

## Reproduce

From the Lab on the pinned revision, dispatch the committed plans on `main` one at a time. The survival confirmation only runs after the registered pilot gate passes.

```sh
gh workflow run compare.yml --ref main -f experiment=experiments/classical-survival.json -f shards=16 -f confirm=true
gh workflow run compare.yml --ref main -f experiment=experiments/classical-pairs.json -f shards=16
```

To repeat a single start, extract its `trial.header.config` from the receipt, check out the pinned remake revision, and use [the campaign-trial commands](https://github.com/diegoami/imperial_conquest_2/blob/task/campaign-research/docs/strategy/classical-campaign-research.md#reproduction). Keep order journals outside source control.
