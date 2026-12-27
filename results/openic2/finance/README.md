# OpenIC2 · finance

Should the strategist keep enough credit to lose its three largest towns, and hold its tax rate steady?

[Plan](../../../experiments/openic2/finance.json) `66f34127959d` · [every game](results.tsv) · 1320 games. Computed by `openic2_trial.py report`; do not edit.

The candidate is the best of eight variants in development games with six small nations (seeds 1001 to 1010, the best three also 1011 to 1030). In 180 pairs it lost 78 seats against 96, 11 against 65 of them to debt and 46 against 18 to conquest, and held 10 cities more, with a standard error of 8. Being the best of several flatters it, so only the games below count. Besides the lab's campaign check, the change goes into OpenIC2 only if no nation with a win in the control loses more seats and wins fewer games.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1.5-dev | [934b2f2](https://github.com/diegoami/OpenIC2/tree/934b2f28c5422304aafa988301bb29e7576283b8) | 100 | 56 | 212 | 123 | 57 | 32 | 179.7 | 1.59 |
| reserve3-steady | [934b2f2](https://github.com/diegoami/OpenIC2/tree/934b2f28c5422304aafa988301bb29e7576283b8) | 91 | 66 | 213 | 31 | 95 | 87 | 177.2 | 1.67 |

Against v0.1.5-dev, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| reserve3-steady | 25 / 34, p = 0.3 | 101 / 100, p = 1 | -2.5 (-13.2 to +8.1) | +0.08 (-0.02 to +0.18) | review |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | v0.1.5-dev | reserve3-steady |
|---|---|---|
| ptolemaic | 39 / 0 / 322 | 34 / 2 / 323 |
| seleucid | 37 / 2 / 315 | 34 / 2 / 314 |
| carthage | 23 / 1 / 285 | 22 / 4 / 288 |
| rome | 0 / 13 / 211 | 0 / 11 / 205 |
| greece | 1 / 9 / 245 | 0 / 8 / 247 |
| macedonia | 0 / 17 / 167 | 0 / 18 / 172 |
| media | 0 / 16 / 157 | 1 / 14 / 163 |
| armenia | 0 / 42 / 54 | 0 / 38 / 63 |
| bithynia | 0 / 39 / 73 | 0 / 39 / 54 |
| thracia | 0 / 24 / 135 | 0 / 33 / 109 |
| numidia | 0 / 49 / 12 | 0 / 44 / 12 |
