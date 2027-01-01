# OpenIC2 · watch-remaining-civs

Which of these OpenIC2 starts produces a replayable Watch victory for thracia, gaul, celtiberia, numidia, illyria, dacia, galatia?

[Plan](../../../experiments/openic2/watch-remaining-civs.json) `362de57f94db` · [every game](results.tsv) · 448 games. Computed by `openic2_trial.py report`; do not edit.

Exploratory search for reproducible showcases. The paired campaign check does not select a new live default.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| standard | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 1 | 94 | 57 | 7 | 30 | 37.5 | 1.58 |
| capital-strikes | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 2 | 93 | 56 | 7 | 30 | 38.3 | 1.62 |
| expansion | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 102 | 79 | 9 | 14 | 30.6 | 1.44 |
| fixes-off | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 1 | 91 | 54 | 7 | 30 | 41.6 | 1.52 |

Against standard, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| capital-strikes | 0 / 0, p = 1 | 1 / 2, p = 1 | +0.7 (-7.5 to +9.0) | +0.03 (-0.17 to +0.23) | held |
| expansion | 0 / 0, p = 1 | 13 / 5, p = 0.096 | -7.0 (-23.6 to +9.6) | -0.19 (-0.68 to +0.30) | review |
| fixes-off | 0 / 0, p = 1 | 10 / 13, p = 0.68 | +4.1 (-24.4 to +32.6) | +0.01 (-0.42 to +0.44) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | standard | capital-strikes | expansion | fixes-off |
|---|---|---|---|---|
| thracia | 0 / 8 / 133 | 0 / 7 / 134 | 0 / 9 / 114 | 0 / 4 / 172 |
| gaul | 0 / 16 / 22 | 0 / 16 / 22 | 0 / 16 / 26 | 0 / 16 / 24 |
| celtiberia | 0 / 9 / 68 | 0 / 9 / 71 | 0 / 13 / 48 | 0 / 11 / 67 |
| numidia | 0 / 13 / 28 | 0 / 13 / 29 | 0 / 16 / 8 | 0 / 12 / 18 |
| illyria | 0 / 16 / 3 | 0 / 16 / 3 | 0 / 16 / 6 | 0 / 16 / 2 |
| dacia | 0 / 16 / 5 | 0 / 16 / 5 | 0 / 16 / 7 | 0 / 16 / 4 |
| galatia | 0 / 16 / 3 | 0 / 16 / 3 | 0 / 16 / 4 | 0 / 16 / 3 |
