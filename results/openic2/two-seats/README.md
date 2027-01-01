# OpenIC2 two-seat pilot

[Plan](../../../experiments/openic2/scenarios/two-seats.json) · [Results by seat](results.tsv) · [Playable scenarios](https://github.com/opengameslab/OpenIC2/pull/37)

Nine campaigns reached an ending and replayed from recorded orders. Each strategist ran independently. The Dacia and Galatia trials used Survival with conservative planning. The Illyria trial used Survival with standard planning. Every trial used player reports, Focus 3, battle maps for player battles, strength for computer-only battles, and all fixes.

| Scenario | Seed | First nation's solo result | First nation's two-seat result | Second nation's result |
|---|---:|---|---|---|
| Dacia and Thracia | 165 | Conquered on 51 | Conquered on 109 | Thracia conquered on 68 |
| Dacia and Thracia | 171 | Conquered on 184 | Conquered on 101 | Thracia conquered on 59 |
| Galatia and Bithynia | 165 | Conquered on 50 | Conquered on 49 | Bithynia overthrown on 384 with 53 towns, peak 85 |
| Galatia and Bithynia | 171 | Conquered on 26 | Conquered on 79 | Bithynia conquered on 96 |
| Illyria and Greece | 157 | — | Conquered on 57 | Greece reached turn 480 with 323 towns |

Dacia and Galatia each held out longer on one seed when the ally was also controlled. The other seed was worse for each. The allied seats continued after Galatia and Illyria fell in the two longest games. No seat reached the 334-town victory condition. Changing who leads the ally also changes how its turns and battles run, so these runs compare campaign setups and leave the effect of coordinated play open.

On solo Illyria's first turn in seed 157, all 15 other nations accepted an alliance when each was approached in a separate fresh start. Greece, Macedonia, Dacia, and Thracia were nearby options at peace. An alliance with a nation already at war can bring Illyria into that war. The scenario prepares the alliance with Greece before the first turn.

To reproduce privately with your own data:

```sh
python3 openic2_pairs.py ../OpenIC2 experiments/openic2/scenarios/two-seats.json /tmp/two-seats.tsv
```

Set `OPENIC2_DATA` to your own data file before running. The runner builds the pinned revision in the plan, requires each campaign to replay, and writes the numerical summaries after the runs finish. Replay counts in two-seat games count both seats' turns in the same game.
