# OpenIC2 · defensive-opening

Does defending home towns for the first 36 turns help Dacia and Galatia survive?

[Plan](../../../experiments/openic2/defensive-opening.json) `19283c9a1142` · [every game](results.tsv) · 48 games. Computed by `openic2_trial.py report`; do not edit.

Exploratory paired trials on fresh seeds. All arms retain the standard credit budget. The experimental opening lasts 36 turns.

[Trial patch](../../../experiments/openic2/defence/opening.patch) `54c6d776ac7f`.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| standard | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 16 | 9 | 0 | 7 | 4.2 | 0.88 |
| guard-opening | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 16 | 6 | 0 | 10 | 2.9 | 0.49 |
| guard-and-allies | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 16 | 5 | 0 | 11 | 2.4 | 0.69 |

Against standard, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| guard-opening | 0 / 0, p = 1 | 0 / 0, p = 1 | -1.3 (-5.2 to +2.5) | -0.34 (-1.66 to +0.99) | review |
| guard-and-allies | 0 / 0, p = 1 | 0 / 0, p = 1 | -1.9 (-5.9 to +2.1) | -0.18 (-1.50 to +1.13) | review |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | standard | guard-opening | guard-and-allies |
|---|---|---|---|
| dacia | 0 / 8 / 4 | 0 / 8 / 4 | 0 / 8 / 3 |
| galatia | 0 / 8 / 4 | 0 / 8 / 2 | 0 / 8 / 2 |
