# OpenIC2 · watch-thracia-followup-134

Can Thracia finish the near-victory on seed 134 with smaller landing groups?

[Plan](../../../experiments/openic2/watch-thracia-followup-134.json) `4570692f506a` · [every game](results.tsv) · 2 games. Computed by `openic2_trial.py report`; do not edit.

Targeted exploratory comparison on a seed selected from the seven-nation search. A verified victory qualifies for Watch on its own settings.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fixes-off | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 1 | 0 | 0 | 0 | 0 | 323.0 | 0.83 |
| small-landing-groups | [c590722](https://github.com/diegoami/OpenIC2/tree/c590722c3dbcb70887d3fdeae45529e93b8d4229) | 0 | 0 | 0 | 0 | 0 | 0 | 268.0 | 1.88 |

Against fixes-off, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| small-landing-groups | 0 / 0, p = 1 | 0 / 0, p = 1 | -55.0 (-inf to +inf) | +1.04 (-inf to +inf) | review |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | fixes-off | small-landing-groups |
|---|---|---|
| thracia | 0 / 0 / 323 | 0 / 0 / 268 |
