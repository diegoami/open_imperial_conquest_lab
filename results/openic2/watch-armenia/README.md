# OpenIC2 · watch-armenia

Which of these OpenIC2 starts produces a replayable Watch victory for armenia?

[Plan](../../../experiments/openic2/watch-armenia.json) `66107c47bd43` · [every game](results.tsv) · 120 games. Computed by `openic2_trial.py report`; do not edit.

Exploratory search for reproducible showcases. The paired campaign check does not select a new live default.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| standard | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 15 | 15 | 0 | 0 | 70.7 | 1.68 |
| small-shores | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 15 | 15 | 0 | 0 | 70.7 | 1.68 |
| capital-strikes | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 15 | 15 | 0 | 0 | 78.9 | 1.77 |
| mercenary-recruiters | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 1 | 14 | 14 | 0 | 0 | 75.6 | 1.59 |
| fixes-off | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 15 | 11 | 2 | 2 | 75.9 | 1.79 |

Against standard, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| small-shores | 0 / 0, p = 1 | 0 / 0, p = 1 | +0.0 (+0.0 to +0.0) | +0.00 (+0.00 to +0.00) | held |
| capital-strikes | 0 / 0, p = 1 | 0 / 0, p = 1 | +8.2 (-5.2 to +21.7) | +0.05 (-0.11 to +0.21) | held |
| mercenary-recruiters | 0 / 0, p = 1 | 0 / 1, p = 1 | +4.9 (-22.9 to +32.7) | -0.08 (-0.27 to +0.11) | held |
| fixes-off | 0 / 0, p = 1 | 5 / 5, p = 1 | +5.2 (-61.3 to +71.6) | +0.50 (-0.51 to +1.50) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | standard | small-shores | capital-strikes | mercenary-recruiters | fixes-off |
|---|---|---|---|---|---|
| armenia | 0 / 15 / 71 | 0 / 15 / 71 | 0 / 15 / 79 | 0 / 14 / 76 | 0 / 15 / 76 |
