# OpenIC2 · rescue

Should an army of the strategist that is in danger join another army, and fight when it is cornered?

[Plan](../../../experiments/openic2/rescue.json) `2236d63f465c` · [every game](results.tsv) · 1980 games. Computed by `openic2_trial.py report`; do not edit.

Played on 2026-12-27, before OpenIC2 used the lab. The plan was [written down before the first game](https://github.com/diegoami/OpenIC2/blob/66f0706/docs/rescue.md), with a stricter rule than the lab's: the 99% interval for destroyed armies below nothing, cities not lower, wins and lost seats not clearly worse. Both arms met it. The wins were not replayed. The game of `join` that did not finish hit a division by zero of the original, corrected since. `join-fight` is in OpenIC2 from [f7dd73a](https://github.com/diegoami/OpenIC2/commit/f7dd73a), see [the report there](https://github.com/diegoami/OpenIC2/blob/f7dd73a/docs/rescue.md).

| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1.4 | [66f0706](https://github.com/diegoami/OpenIC2/tree/66f07061483948f3876303809de0463abc511d65) | 89 | 57 | 204 | 115 | 60 | 29 | 180.1 | 1.77 |
| join | [66f0706](https://github.com/diegoami/OpenIC2/tree/66f07061483948f3876303809de0463abc511d65) | 89 | 60 | 217 | 129 | 67 | 21 | 181.5 | 1.64 |
| join-fight | [66f0706](https://github.com/diegoami/OpenIC2/tree/66f07061483948f3876303809de0463abc511d65) | 96 | 55 | 202 | 120 | 62 | 20 | 182.3 | 1.67 |

Against v0.1.4, with the same nations and seeds:

| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |
|---|---|---|---|---|---|
| join | 38 / 38, p = 1 | 80 / 67, p = 0.32 | +1.4 (-5.5 to +8.3) | -0.13 (-0.22 to -0.04) | blocked (1 unfinished) |
| join-fight | 42 / 35, p = 0.49 | 70 / 72, p = 0.93 | +2.1 (-5.8 to +10.0) | -0.09 (-0.18 to -0.01) | held |

`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. `review` means one of the three is worse. An unfinished game blocks.

Wins / lost seats / mean cities by nation:

| Nation | v0.1.4 | join | join-fight |
|---|---|---|---|
| ptolemaic | 34 / 5 / 316 | 35 / 3 / 317 | 41 / 4 / 320 |
| seleucid | 34 / 2 / 319 | 34 / 1 / 322 | 38 / 0 / 327 |
| carthage | 20 / 3 / 282 | 19 / 4 / 285 | 17 / 1 / 280 |
| rome | 0 / 7 / 228 | 0 / 11 / 228 | 0 / 7 / 227 |
| greece | 1 / 4 / 248 | 0 / 8 / 250 | 0 / 5 / 252 |
| macedonia | 0 / 18 / 171 | 1 / 22 / 165 | 0 / 24 / 167 |
| media | 0 / 15 / 152 | 0 / 15 / 159 | 0 / 13 / 161 |
| armenia | 0 / 40 / 66 | 0 / 42 / 59 | 0 / 37 / 62 |
| bithynia | 0 / 32 / 79 | 0 / 35 / 82 | 0 / 35 / 80 |
| thracia | 0 / 32 / 105 | 0 / 31 / 109 | 0 / 31 / 113 |
| numidia | 0 / 46 / 16 | 0 / 45 / 21 | 0 / 45 / 17 |
