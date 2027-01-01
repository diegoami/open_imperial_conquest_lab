# OpenIC2 · small-nation-survival

Can a survival-first opening keep Illyria, Dacia and Galatia in the game?

[Plan](../../../experiments/openic2/small-nation-survival.json) `f0043f92a92d` · [every game](results.tsv) · 96 games. Computed by `openic2_trial.py report`; do not edit.

Development games on fresh seeds. Pre-existing debt and recurring bills still apply. The fiscal arm caps the spending budget and covers voluntary purse transfers from cash.

[Trial patch](../../../experiments/openic2/survival/opening.patch) `1ebbe73ca4fa`.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| standard | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 24 | 12 | 0 | 12 | 3.6 | 1.35 |
| cash-first | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 24 | 0 | 1 | 23 | 0.5 | 1.11 |
| alliance-first | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 22 | 10 | 1 | 11 | 14.6 | 1.25 |
| survival | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 21 | 0 | 0 | 21 | 13.5 | 1.30 |

Against standard, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| cash-first | 0 / 0, p = 1 | 0 / 0, p = 1 | -3.1 (-5.5 to -0.7) | -0.42 (-1.62 to +0.78) | review |
| alliance-first | 0 / 0, p = 1 | 0 / 2, p = 0.5 | +11.0 (-10.0 to +32.0) | -0.25 (-0.70 to +0.21) | held |
| survival | 0 / 0, p = 1 | 0 / 3, p = 0.25 | +9.9 (-13.8 to +33.7) | -0.20 (-1.43 to +1.02) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | standard | cash-first | alliance-first | survival |
|---|---|---|---|---|
| illyria | 0 / 8 / 2 | 0 / 8 / 0 | 0 / 6 / 35 | 0 / 5 / 40 |
| dacia | 0 / 8 / 5 | 0 / 8 / 1 | 0 / 8 / 5 | 0 / 8 / 0 |
| galatia | 0 / 8 / 4 | 0 / 8 / 0 | 0 / 8 / 4 | 0 / 8 / 0 |
