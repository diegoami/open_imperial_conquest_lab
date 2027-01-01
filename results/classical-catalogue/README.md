# Classical Watch catalogue replays

[Scored survival and two-seat results](scored.md)

These are checks of previously published remake campaigns.
The replay starts a fresh game under the historical map rules with the recorded profile. A second process checks orders and hashes after every seat step.
The standard-rule survival and two-seat comparison plans run separately on Paired campaigns.

| Nation | Seed | Profile | Ending | Turn | Final towns | Peak towns | Replayed steps |
|---|---:|---|---|---:|---:|---:|---:|
| Armenia | 308837099 | standard | Won | 402 | 334 | 334 | 3693 |
| Carthage | 58172 | standard | Won | 355 | 334 | 334 | 3193 |
| Celtiberia | 60407 | conservative | Deadline | 480 | 270 | 272 | 4921 |
| Thracia | 60406 | conservative | Deadline | 480 | 323 | 323 | 3874 |
| Dacia | 60182 | standard | Conquered by Illyria | 419 | 0 | 8 | 6486 |
| Galatia | 60182 | conservative | Deadline | 480 | 244 | 244 | 5303 |
| Gaul | 60410 | budget | Deadline | 480 | 222 | 222 | 5818 |
| Numidia | 60604 | archers-then-saving | Deadline | 480 | 320 | 320 | 5631 |
| Illyria | 60605 | saving | Conquered by Greece | 177 | 0 | 12 | 2846 |

[Exact start configs and replay receipts](replays.json) · [Previously published finishes](https://github.com/diegoami/imperial_conquest_2/blob/ec4da948/docs/strategy/README.md) · [Dacia and Galatia screen](https://github.com/diegoami/imperial_conquest_2/blob/ec4da948/docs/strategy/conservative-campaigns.md#other-civilizations)

Use the receipt's `playbackEngine` for the experiment executable and extract its `config` JSON. The remake's [reproduction guide](https://github.com/diegoami/imperial_conquest_2/pull/2315) gives the build, record and replay commands.

The archived figures use legacy computer peace, map battles between computer seats and continued AI turns. Armenia and Carthage use player reports. The other entries use full information. The two conquest wins above were already in the Watch catalogue.

## Replay-checked two-seat menu starts

These local gameplay checks verified that each fresh start and its two order streams can be reproduced. The standard-rule matched comparison uses Actions. No comparison verdict is assigned to these checks.

Among the checked joint starts, the menu prefers wins, then more surviving seats, then the later first loss. It breaks remaining ties with the first seat’s final towns, both seats’ total final towns and the lower seed.

| Pair | Seed | Diplomacy | Seat | Ending | Turn | Final | Peak | Alliance breaks | In menu |
|---|---:|---|---|---|---:|---:|---:|---|---|
| Dacia–Thracia | 73611001 | Normal | Dacia | Conquered by Thracia | 210 | 0 | 11 | 193 | — |
| Dacia–Thracia | 73611001 | Normal | Thracia | Deadline | 480 | 93 | 93 | 193 | — |
| Dacia–Thracia | 73611001 | Joint | Dacia | Conquered by Greece | 112 | 0 | 11 | 112 | Yes |
| Dacia–Thracia | 73611001 | Joint | Thracia | Conquered by Illyria | 374 | 0 | 30 | 112 | Yes |
| Dacia–Thracia | 73611002 | Joint | Dacia | Conquered by Greece | 86 | 0 | 9 | 86 | — |
| Dacia–Thracia | 73611002 | Joint | Thracia | Unpaid | 141 | 6 | 30 | 86 | — |
| Galatia–Bithynia | 73611003 | Joint | Galatia | Conquered by Seleucid | 40 | 0 | 9 | 40 | — |
| Galatia–Bithynia | 73611003 | Joint | Bithynia | Conquered by Seleucid | 123 | 0 | 13 | 40 | — |
| Galatia–Bithynia | 73611004 | Joint | Galatia | Conquered by Seleucid | 69 | 0 | 9 | 69 | Yes |
| Galatia–Bithynia | 73611004 | Joint | Bithynia | Deadline | 480 | 178 | 178 | 69 | Yes |
| Illyria–Greece | 73611005 | Joint | Illyria | Deadline | 480 | 39 | 39 | — | Yes |
| Illyria–Greece | 73611005 | Joint | Greece | Deadline | 480 | 100 | 100 | — | Yes |
| Illyria–Greece | 73611006 | Joint | Illyria | Deadline | 480 | 26 | 27 | — | — |
| Illyria–Greece | 73611006 | Joint | Greece | Deadline | 480 | 119 | 119 | — | — |

[Exact configurations and replay evidence](joint-start-checks.json)
