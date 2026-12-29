# Issue #32 · Fleet preparation with ordinary quarterly pay

Compare released-style Guard immediately before the fleet change at `ff613523bd0bed2e12902b7e027a9e42e82729f2` and the merged fleet-only change at `6b3194cb34d0a6107a3451d985808df4b432cf26`. The diff adds the native fleet preparation choice, its strategy wiring, tests and observer diagnostics. Both commits use the identical data tree `ba6962449d87a4f96fa76298bda1add0c83f18c4`. Pay remains the ordinary quarterly policy and all campaigns use the Classical Mediterranean, shipped Guard, the human seat, player information, Focus v3, formula for other nations and repeated interrupted turns. The lab adds read-only receipts to both builds and replay metadata. It calls the native fleet policy exactly once.

Use [ten fresh development starts per nation](../../experiments/regional/issue-32.json). The [440-pair reserve](../../experiments/regional/issue-32-confirmation.json) is disjoint and uses the same policy. Advance only if the campaign totals match or improve for wins, seats lost and final towns, at least one early order boards, and the pooled on-time landing share is at least equal. Apply the same checks to confirmation and inspect any concentrated national harm. Replay every win.

The [diagnostic pair](../../experiments/regional/issue-32-diagnostic.json), Ptolemaic seed 31181970, is outside both scored sets. The registered comparison does not use this one outcome to estimate an effect. It checks the first differing order and records whether the prepared fleet actually boarded.

The observation records ready and projected long routes before assignment, counts each army and directed shore pair once, and includes arrivals, wrong shores, abandonments and unresolved trips. Use the same 20-round on-time window as #23. An order without a first accepted boarding by the end counts as unused. Distinguish construction, repair, supply, positioning, occupied and unassigned wait turns at the loading shore, and direct fleet spending. Treasury debits omit upkeep and fleet-purse payments. Record actual fleet orders, eligible straits or idle ships skipped by the native candidate, first boardings and national payroll falls.

## Diagnostic observations

The control won with 334 towns at round 348. The merged fleet policy expired at round 480 with 328. Their first 852 seat steps matched. On round 57 the candidate ordered 100 ships at Euhesperides, where the control's next order was a land move. The prepared `fs113` disappeared at round 126 without any observed boarding. The candidate skipped a same-tile strait 29 times in this diagnostic. Both terminal hashes matched the issue's supplied evidence, and all 6,652 seat steps across the two campaigns replayed. This seed is excluded from development and confirmation.

## Development results

The grid contains **110 pairs** and **220 campaigns**, with **20 winning replays** across 64,029 checked seat steps. [Permanent records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/regional/issue-32/52514968379-1)

The campaign check failed. The fleet behavior check failed.

| Compared group | Pairs | Wins | Lost seats | Paired final cities ± SE | Wins gained / lost |
|---|---:|---:|---:|---:|---:|
| All | 110 | 11 → 9 | 30 → 31 | -0.01 ± 0.89 | 0 / 2 |
| armenia | 10 | 0 → 0 | 7 → 7 | +0.00 ± 0.00 | 0 / 0 |
| bithynia | 10 | 0 → 0 | 4 → 4 | +0.00 ± 0.00 | 0 / 0 |
| carthage | 10 | 1 → 1 | 0 → 0 | +0.00 ± 0.00 | 0 / 0 |
| greece | 10 | 0 → 0 | 1 → 1 | +5.40 ± 7.14 | 0 / 0 |
| macedonia | 10 | 0 → 0 | 5 → 6 | -4.10 ± 4.10 | 0 / 0 |
| media | 10 | 0 → 0 | 0 → 0 | +0.00 ± 0.00 | 0 / 0 |
| numidia | 10 | 0 → 0 | 8 → 8 | +0.00 ± 0.00 | 0 / 0 |
| ptolemaic | 10 | 7 → 5 | 0 → 0 | -4.00 ± 2.90 | 0 / 2 |
| rome | 10 | 0 → 0 | 1 → 1 | +4.90 ± 3.21 | 0 / 0 |
| seleucid | 10 | 3 → 3 | 0 → 0 | +0.70 ± 0.70 | 0 / 0 |
| thracia | 10 | 0 → 0 | 4 → 4 | -3.00 ± 3.00 | 0 / 0 |

| Engine-reported lost-seat cause | Control | Candidate |
|---|---:|---:|
| Unpaid | 12 | 12 |
| Unpopularity | 10 | 11 |
| Conquered | 8 | 8 |

### Fleet behavior

| Metric | Control | Fleet preparation |
|---|---:|---:|
| Opportunities | 376 | 332 |
| Landed within 20 rounds | 92 | 79 |
| Abandoned | 219 | 194 |
| Unfinished | 42 | 39 |
| Orders | 1,087 | 1,103 |
| First boardings | 509 | 510 |
| Orders never used to board | 578 | 593 |
| Advance orders | 0 | 13 |
| Advance orders eventually boarded | 0 | 4 |
| Straits skipped | 0 | 455 |
| Idle-fleet cases skipped | 0 | 16 |
| Construction wait | 33 | 29 |
| Position wait | 33 | 41 |
| Repair wait | 154 | 143 |
| Supply wait | 331 | 349 |
| Unassigned wait | 36 | 35 |
| Occupied wait | 0 | 0 |
| Other wait | 50 | 49 |
| Direct order spending | 1,060,760 | 1,075,550 |
| Direct supply spending | 0 | 0 |
| Direct repair spending | 149,135 | 150,332 |

The on-time share changed from **24.5% to 23.8%**. On 41 starts with the same first qualifying opportunity, the count on time was 5 versus 5. The matched subset is descriptive. All unresolved opportunities stay in the pooled denominator.

**Decision.** Leave the 440 confirmation pairs unused. Under quarterly pay, fleet preparation gave up two Ptolemaic wins, lost one additional Macedonian seat and did not improve the on-time share. Four of 13 advance orders eventually boarded a passenger. The matched first opportunity was even. This development grid flags a regression under the shipped pay rule for the owner. It remains separate from the issue #17 fleet result under early pay.
