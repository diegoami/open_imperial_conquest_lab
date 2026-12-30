# #40 · Protect recruitment during expansion and local threats

**Keep the live default.** D matched the live victory count, lost an additional seat and averaged 2.6875 fewer cities in the pilot. The non-regression check failed. The 64 confirmation pairs stayed unused. The registered Macedonia and Armenia comparison is separate and cannot overturn this result.

[Issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/40) · [Decision rule](../../RULES.md) · [Game source](https://github.com/diegoami/imperial_conquest_2/tree/4ec0622cb104294240380061cdbc66605e51c6bc) · [Lab revision](https://github.com/diegoami/open_imperial_conquest_lab/commit/a87272e1b6abd84e6b3e2c25afdf630d0c04a727)

## What changed

All three variants use the same pinned binary, Classical Faithful, human seat privileges, player reports for campaign and battle, Focus v3, Guard, tactical map resolution for other nations, automatic computer peace, continued interrupted turns and a 480-round deadline. Live is the primary control. C is the pressure reserve from [#39](../issue-39/README.md). D starts with C, then lets an otherwise affordable regular order through if holdings grew over the last six turns, or if a nearby friendly town faces a stronger hostile field army than its best nearby friendly army. The proximity test uses ten tiles and a shared landmass, excludes embarked forces and does not guarantee timely arrival.

The growth check comes first. Accepted exceptions count orders. Deferrals count batches, including repeated attempts that the ordinary recruitment rules might also reject. Pressure and the eligible orders change as the campaign develops. An exception that changes an early order can lead to more deferrals later. The numbers below include all final city counts, including lost seats. Near means 300–333 cities at expiry.

## Pilot · 16 nations, one fresh start each

[Plan](../../experiments/issue-40.json) · [Actions](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52833196007) · [Permanent results](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-40/52833196007-1/pilot) · [Paired endings](pilot.csv)

| Player | Wins | Near | Lost seats | Debt | Unity | Conquered | Mean cities | Deferrals |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Live | 1 | 1 | 5 | 2 | 1 | 2 | 128.88 | 0 |
| C | 1 | 1 | 6 | 2 | 0 | 4 | 123.13 | 53 |
| D | 1 | 1 | 6 | 2 | 1 | 3 | 126.19 | 85 |

All 48 campaigns completed. All three Ptolemaic victories on 73110013 replayed to 334 cities on round 359 with identical hashes. The three winning journals cover 8,772 replay steps. D accepted 16 orders during growth and 19 for local defence. Another 17 attempts were refused. The first regular recruitment refusal in each affected trace cited the mobilization cap. Ten of D's terminal hashes matched live.

- Bithynia 73110002 survived with 23 towns under D, up from conquest on turn 39 under C but down from 111 under live. D kept recruits at Sinope on turn 12 when nearby Amisus had no friendly field strength against 22,360. It first diverged from live in the turn summaries on turn 79, retaining 600 talents.
- Celtiberia 73110004 deferred archers on turn 53. D later allowed reinforcements when Numantia faced 17,160 against 3,904. Carthage conquered it on turn 179 instead of 152 under C. Live reached the deadline with 52 cities.
- D preserved Numidia's seat but lost Thracia to low unity, unlike live. Its other city differences against live were Armenia +15 and Media +39.
- Armenia 73110001 deferred once on turn 44 and reached 170 cities under both candidates versus 155 live. Macedonia 73110010 made no deferrals. All three reached 152.

The first differing summaries identify decisions to investigate. They cannot establish that a specific order caused an ending hundreds of turns later.

## Separate Armenia and Macedonia comparison · six fresh starts each

[Plan](../../experiments/issue-40-focus.json) · [Actions](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52834064864) · [Permanent results](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-40-focus/52834064864-1/fixed) · [Paired endings](focus.csv)

| Nation | Player | Wins | Near | Lost seats | Debt | Conquered | Mean cities |
|---|---|---:|---:|---:|---:|---:|---:|
| Macedonia | Live | 0 | 1 | 1 | 0 | 1 | 204.00 |
| Macedonia | C | 0 | 1 | 1 | 0 | 1 | 189.50 |
| Macedonia | D | 0 | 1 | 1 | 0 | 1 | 198.50 |
| Armenia | Live | 0 | 0 | 3 | 2 | 1 | 98.50 |
| Armenia | C | 0 | 0 | 4 | 2 | 2 | 67.50 |
| Armenia | D | 0 | 0 | 4 | 2 | 2 | 77.00 |

All 36 campaigns completed. D averaged 13.5 fewer cities than live and lost one more seat. No wins occurred in this set. D accepted 12 growth orders and seven local defence orders, had six refused attempts and deferred ten batches.

**Macedonia.** Four D results exactly matched live, including 321 of 334 cities on 73110107, the strongest finish. On 73110108 D issued recruits at Pella when Philippi was exposed on turn 108. It ended on 220 cities, up from 136 under C but below live's 227. On 73110109 it allowed training for the same town on turn 171 and ended on 144 against 174 under C and 170 live. All variants lost the same seat to Greece on 73110110.

**Armenia.** Five D results exactly matched live. Growth exceptions restored the 253-city live result on 73110103 but also removed C's 33-city advantage on 73110105. On 73110101 both C and D lost to Seleucid in round 68 while live survived with 129. D deferred archers once at turn 30 while holding ten cities, after losing Cotyora. It kept 136 additional talents while its last field army fought and disappeared. By turn 31 both treasuries matched and by 32 both reported a 14,000-strong army. This is a timing difference worth examining, not proof the single deferral caused the eventual defeat.

## Interpretation and checks

D improved mean final holdings relative to C in both sets, but matched C's seat losses and failed both primary comparisons with live. D never finished ahead of live on any of the twelve focused starts. In particular it did not prevent either Armenian debt loss. A future study should distinguish an affordable order that would actually be accepted from one blocked by mobilization, and measure when trained forces could reach the front. Do not select thresholds from these results and treat these same starts as confirmation.

The two exact grids, native settings, pinned game and data, lab commit, runner digests, pressure checks, exception receipts and terminal records were checked against the public results and downloaded Actions traces. All three winning journals matched their terminal hashes. The local host suite passed 172 tests and the lab suite passed 31. Earlier diagnostics below used different starts and are excluded from both scored sets.

## Diagnostic checks on previously used #39 starts

Game candidate D at 4ec0622cb104294240380061cdbc66605e51c6bc. These three known starts tested the decisions locally before the scored run. They are excluded from both fresh plans. All 10,205 steps replayed successfully. [Diagnostic records](diagnostics.json). See [#39](../issue-39/README.md) for the earlier controls.

| Nation | Seed | Live | C | D |
|---|---:|---|---|---|
| Bithynia | 73109202 | 264 at expiry | Debt, 15 at 85 | 264 at expiry |
| Macedonia | 73109308 | 150 at expiry | Conquered, 0 at 304 | 153 at expiry |
| Armenia | 73109304 | Debt, 8 at 112 | 150 at expiry | Debt, 7 at 121 |

Bithynia grew from 12 to 16 cities before turn 25. D permitted both archer orders at Sinope and matched the live terminal hash. Macedonia kept two orders at Pella on turn 24 when Abdera faced an estimated 8,710 enemy field strength against no nearby friendly field strength. D also kept two normal reserve deferrals later. Armenia grew from 11 to 12 towns on turn 34. D spent 68 on archers and eventually lost the seat C had preserved. It also deferred two batches, starting on turn 52. This is an important counterexample to overriding a reserve for any growth.

D uses player reports and a ten-tile same-landmass proximity check. Proximity does not establish that a recruit will train or arrive in time. Regional data, live gameplay rules and the desktop default are unchanged.
