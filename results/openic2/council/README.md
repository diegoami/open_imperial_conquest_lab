# OpenIC2 · council

Does a first decision layer, which weighs a fleet in advance, taxes and home defence against their cost in the situation at hand, play without regression against fixed limits?

[Plan](../../../experiments/openic2/council.json) `d0333e8381ce` · [every game](results.tsv) · 1320 games. Computed by `openic2_trial.py report`; do not edit.

Development: 550 pairs with seeds 1001 to 1050, 82 wins to 81, 162 lost seats to 167, +2.5 cities with a standard error of 3.0. No number was changed after the first 220 pairs. Watch Carthage, Macedonia and Numidia, which did worse there. The owner's rule decides: more human judgement is accepted if there is no regression. With 660 pairs chance alone moves wins and lost seats by about 10 and mean cities by about 3. So the layer passes with at most 10 wins fewer, at most 10 lost seats more and at most 3 cities fewer than the control, and if no single nation with wins in the control has both fewer wins and more lost seats beyond one standard error of its own paired differences. The lab's stricter campaign check is reported too. Passing shows no regression, not a stronger player.

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1.5-play | [1dc009e](https://github.com/diegoami/OpenIC2/tree/1dc009ee84ac02591ff579f015211c2cefb99ab4) | 86 | 74 | 208 | 118 | 66 | 24 | 182.6 | 1.59 |
| council-tfd | [1dc009e](https://github.com/diegoami/OpenIC2/tree/1dc009ee84ac02591ff579f015211c2cefb99ab4) | 97 | 59 | 183 | 114 | 36 | 33 | 189.1 | 1.64 |

Against v0.1.5-play, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| council-tfd | 45 / 34, p = 0.26 | 47 / 72, p = 0.027 | +6.4 (+0.4 to +12.4) | +0.06 (-0.03 to +0.15) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | v0.1.5-play | council-tfd |
|---|---|---|
| ptolemaic | 30 / 2 / 318 | 42 / 1 / 325 |
| seleucid | 35 / 1 / 322 | 39 / 1 / 323 |
| carthage | 19 / 3 / 284 | 15 / 2 / 283 |
| rome | 1 / 8 / 226 | 0 / 7 / 225 |
| greece | 1 / 7 / 254 | 1 / 5 / 259 |
| macedonia | 0 / 16 / 184 | 0 / 17 / 176 |
| media | 0 / 13 / 154 | 0 / 8 / 186 |
| armenia | 0 / 37 / 71 | 0 / 35 / 81 |
| bithynia | 0 / 40 / 64 | 0 / 36 / 62 |
| thracia | 0 / 34 / 118 | 0 / 21 / 140 |
| numidia | 0 / 47 / 14 | 0 / 50 / 19 |
