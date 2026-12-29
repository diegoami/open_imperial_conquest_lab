# Issue #31 · Early mercenary pay on the released scenario catalog

[Issue #29](../issue-29/README.md) verified all 289 opening seats. The pinned release has mercenary offers or starting mercenaries in the two desktop Classical scenarios. Neither source of mercenaries exists in the other 18 public choices. Their 257 seats are ineligible for a scored early-pay comparison under the pinned data. Restock returns without drawing when the world has no templates. Standing recruitment does not create mercenary units. [Data issue #2198](https://github.com/diegoami/imperial_conquest_2/issues/2198)

The development grid compares the exact issue #15 post-march purse addition against quarterly pay in the two eligible scenarios only. It visits underfunded mercenary armies beside eligible towns, reuses the ordinary transfer order, and caps the purse goal at one quarter of wages plus 20 with a 1,000-talent maximum. It keeps the release's Guard, regular payday, recruitment, hiring, taxes, defence and fleet behavior. Both arms use the same release and player information. The observer separately counts transfers that cross a projected national credit reserve. This receipt does not change order eligibility. The live pull request has an additional reserve check and is separate from the issue #15 policy tested here. [Live pay proposal](https://github.com/diegoami/imperial_conquest_2/pull/2288)

[Development](../../experiments/regional/issue-31.json) uses four fresh paired starts per seat, for 128 pairs across the 32 eligible seats. [Confirmation](../../experiments/regional/issue-31-confirmation.json) reserves ten independent starts per seat, for 320 pairs. Advance unchanged only after actual accepted early transfers, lower mercenary desertions per played round and the campaign check for wins, lost seats and final cities. Apply the same rules on confirmation and review each scenario separately for harm. Replay every win.

The [preflight](../../experiments/regional/issue-31-diagnostic.json) retains Rome in Italy at seed 500 as a no-op check and the recorded Macedonia opening as a known local funding opportunity. These seeds do not enter either scored grid. Record purse desertion, projected treasury pressure, and national payroll, conquest and unpopularity as separate events.

## Diagnostic observations

Rome in Italy produced no purse activity in either arm. Both runs ended at round 61 with 12 towns, reported the national payroll fall, and reproduced the #29 terminal hash in 734 replayed seat steps each.

Classical Macedonia at seed 770287591 provided both a usable town visit and a cash-pressure case. The first early transfer, for 335 talents on round six, crossed the lab's projected payroll reserve and the existing game order accepted it. This demonstrates why the observation and the live proposal's additional reserve check matter. On this single start the released seat fell unpaid at round 58 and the early-pay seat fell to unpopularity at round 200. Both journals replayed. The outcome cannot establish whether the transfer caused either fall.

## Development results

The grid contains **128 pairs** and **256 campaigns**, with **13 winning replays** across 45,248 checked seat steps. [Permanent records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/regional/issue-31/52511451864-1)

The campaign check failed. The purse behavior check passed.

| Compared group | Pairs | Wins | Lost seats | Paired final cities ± SE | Wins gained / lost |
|---|---:|---:|---:|---:|---:|
| All | 128 | 7 → 6 | 31 → 28 | +3.06 ± 5.40 | 3 / 4 |
| classical-mediterranean | 64 | 7 → 6 | 30 → 27 | +7.47 ± 10.51 | 3 / 4 |
| example-classical-improved | 64 | 0 → 0 | 1 → 1 | -1.34 ± 2.58 | 0 / 0 |

| Engine-reported lost-seat cause | Control | Candidate |
|---|---:|---:|
| Unpaid | 13 | 14 |
| Unpopularity | 4 | 3 |
| Conquered | 14 | 11 |

### Pay and desertion

| Group | Deserted per 100 rounds | Accepted early transfers | Early talents moved | Opportunities crossing the projected payroll reserve |
|---|---:|---:|---:|---:|
| All | 109,060 → 61,642 | 9,016 | 1,724,106 | 141 → 178 |
| classical-mediterranean | 123,110 → 58,062 | 7,618 | 1,546,022 | 141 → 178 |
| example-classical-improved | 66,192 → 72,578 | 1,398 | 178,084 | 0 → 0 |

Reserve crossings are projected credit-pressure observations. Unpaid falls are national outcomes reported by the engine.

**Decision.** Leave the 320 confirmation pairs unused. Early funding reduced desertion across the development grid and gave up one net win. It reduced desertion in Desktop Classical Faithful, while Desktop Classical Improved showed higher desertion and a small negative mean town difference. The candidate recorded one additional unpaid national fall overall. The two regimes supply different evidence about the purse decision. These development results do not decide the separate live proposal with its extra reserve check.
