# OpenIC2 joint-alliance reruns

[Plan](../../../experiments/openic2/scenarios/joint-alliance.json) · [Results by seat](results.tsv) · [Earlier campaigns](../two-seats/README.md) · [Game setting](https://github.com/opengameslab/OpenIC2/pull/37)

The five two-seat campaigns from the earlier pilot ran again with the same seeds, strategist profiles and battle settings. The only configured difference was the joint-alliance rule. The game shares opening and newly declared wars across the two seats while they are both player-controlled. A separate peace leaves the pact in force. Each seat still runs its own strategist. All five campaigns replayed from recorded orders.

| Scenario | Seed | First seat, earlier → joint alliance | Second seat, earlier → joint alliance |
|---|---:|---|---|
| Dacia and Thracia | 165 | Conquered on 109 → conquered on 44 | Conquered on 68 → conquered on 215 |
| Dacia and Thracia | 171 | Conquered on 101 → conquered on 95 | Conquered on 59 → conquered on 180 |
| Galatia and Bithynia | 165 | Conquered on 49 in both | Overthrown on 384 with 53 towns in both |
| Galatia and Bithynia | 171 | Conquered on 79 → deadline with 38 towns | Conquered on 96 → deadline with 168 towns |
| Illyria and Greece | 157 | Conquered by Greece on 57 → deadline with 72 towns | Deadline with 323 towns → deadline with 146 towns |

Both seats survived to the turn-480 deadline in two of the five reruns. They were Galatia and Bithynia on seed 171, and Illyria and Greece on seed 157. In the earlier five games Greece was the only seat to reach that deadline. Dacia fell sooner on both seeds and Thracia held out longer on both. No seat reached the 334-town victory condition. This is a comparison on the same five seeds.

Set `OPENIC2_DATA` to your own data file and run the pinned plan locally:

```sh
python3 openic2_pairs.py ../OpenIC2 experiments/openic2/scenarios/joint-alliance.json /tmp/joint-alliance.tsv
```
