# #40 · Protect recruitment during expansion and local threats

## Diagnostic checks on previously used #39 starts

Game candidate D at 4ec0622cb104294240380061cdbc66605e51c6bc. These three known starts tested the decisions locally before the scored run. They are excluded from both fresh plans. All 10,205 steps replayed successfully. [Diagnostic records](diagnostics.json). See [#39](../issue-39/README.md) for the earlier controls.

| Nation | Seed | Live | C | D |
|---|---:|---|---|---|
| Bithynia | 73109202 | 264 at expiry | Debt, 15 at 85 | 264 at expiry |
| Macedonia | 73109308 | 150 at expiry | Conquered, 0 at 304 | 153 at expiry |
| Armenia | 73109304 | Debt, 8 at 112 | 150 at expiry | Debt, 7 at 121 |

Bithynia grew from 12 to 16 cities before turn 25. D permitted both archer orders at Sinope and matched the live terminal hash. Macedonia kept two orders at Pella on turn 24 when Abdera faced an estimated 8,710 enemy field strength against no nearby friendly field strength. D also kept two normal reserve deferrals later. Armenia grew from 11 to 12 towns on turn 34. D spent 68 on archers and eventually lost the seat C had preserved. It also deferred two batches, starting on turn 52. This is an important counterexample to overriding a reserve for any growth.

D uses player reports and a ten-tile same-landmass proximity check. Proximity does not establish that a recruit will train or arrive in time. Regional data, live gameplay rules and the desktop default are unchanged.
