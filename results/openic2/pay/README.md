# OpenIC2 · pay

Should the council decide for every army whether its mercenaries are paid ahead, instead of always for three nations and never for the others?

[Plan](../../../experiments/openic2/pay.json) `8d54acd997c1` · [every game](results.tsv) · 1980 games. Computed by `openic2_trial.py report`; do not edit.

Development, seeds 1001 to 1030, 330 pairs against version 0.1.6: pay-decision 51 wins to 53, 92 lost seats to 93, +9.3 cities with a standard error of 3.5; pay-always 55 to 53, 92 to 93, +9.3 with 4.3. pay-decision was named the candidate before these games, and no number was changed after them. Primary comparison: pay-decision against v0.1.6. It passes with at most 10 wins fewer, at most 10 lost seats more and at most 3 cities fewer than the control, and if no single nation with wins in the control has both fewer wins and more lost seats beyond one standard error of its own paired differences. pay-always is there to show whether the decision itself helps. For Ptolemaic, Seleucid and Carthage it is the control. If pay-decision passes it goes in, whatever pay-always does, by the owner's wish that behaviour depends on circumstances, unless pay-always beats it by more than 10 wins, 10 lost seats or 6 cities. Restarted: a first run with engine 7a3e63c stopped after 567 of the games, because a game of the control crashed on a fault of the original (an army lost at sea was struck from the wrong fleet). The fault is corrected in all three versions. No result of the first run was looked at, all its games are played again, and nothing else in this plan has changed.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1.6 | [8b3feb3](https://github.com/diegoami/OpenIC2/tree/8b3feb3a0c4618aba131a9c97f695314f05f6d0b) | 100 | 67 | 184 | 113 | 38 | 33 | 190.7 | 1.62 |
| pay-decision | [8b3feb3](https://github.com/diegoami/OpenIC2/tree/8b3feb3a0c4618aba131a9c97f695314f05f6d0b) | 107 | 87 | 183 | 118 | 34 | 31 | 192.7 | 1.73 |
| pay-always | [8b3feb3](https://github.com/diegoami/OpenIC2/tree/8b3feb3a0c4618aba131a9c97f695314f05f6d0b) | 105 | 88 | 184 | 119 | 39 | 26 | 193.2 | 1.72 |

Against v0.1.6, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| pay-decision | 29 / 22, p = 0.4 | 48 / 49, p = 1 | +2.0 (-5.2 to +9.1) | +0.12 (+0.04 to +0.20) | held |
| pay-always | 7 / 2, p = 0.18 | 52 / 52, p = 1 | +2.5 (-5.3 to +10.2) | +0.11 (+0.03 to +0.20) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | v0.1.6 | pay-decision | pay-always |
|---|---|---|---|
| ptolemaic | 49 / 1 / 330 | 46 / 2 / 326 | 49 / 1 / 330 |
| seleucid | 33 / 1 / 321 | 37 / 0 / 326 | 33 / 1 / 321 |
| carthage | 16 / 0 / 294 | 20 / 0 / 298 | 16 / 0 / 294 |
| rome | 0 / 7 / 237 | 1 / 7 / 234 | 1 / 8 / 235 |
| greece | 1 / 0 / 261 | 2 / 0 / 279 | 1 / 4 / 269 |
| macedonia | 0 / 18 / 178 | 0 / 19 / 173 | 1 / 22 / 162 |
| media | 0 / 11 / 175 | 1 / 14 / 185 | 3 / 10 / 200 |
| armenia | 0 / 40 / 73 | 0 / 37 / 74 | 0 / 36 / 84 |
| bithynia | 1 / 34 / 82 | 0 / 30 / 89 | 1 / 30 / 95 |
| thracia | 0 / 25 / 129 | 0 / 29 / 121 | 0 / 25 / 121 |
| numidia | 0 / 47 / 19 | 0 / 45 / 16 | 0 / 47 / 14 |
