# Issue #30 · Baseline across all public scenarios

Use the released v0.14.0 Strategist pinned in [issue #29](../issue-29/README.md). Every game uses the human seat, shipped Guard, campaign and battle player reports, Focus v3, formula for other nations and repeated interrupted turns. No experimental policies enter this baseline. The data tree and opening inventory digest are pinned alongside the engine in each plan.

Run the seven [smoke starts](../../experiments/regional/issue-30-smoke.json) first. They exercise different map shapes, total conquest, domination, and the Italy variant with arrivals. Smoke outcomes serve as runner checks and do not enter the baseline. Then run [one fresh start per legal seat](../../experiments/regional/issue-30.json), 289 campaigns across the 20 public choices. [One separate start per seat](reserve.json) is reserved for an independent repeat. Each scenario variant stays separate. This is coverage across seats with a single observation per seat. It cannot estimate a national win rate at useful precision.

Use the engine's declared winner and deadline. At expiry, a descriptive near win holds at least 90% of all towns for total conquest, or has a current war and up to 10% of the map's towns still held by hostiles for domination. Record objective progress, city share, turns and the reported seat-fall reason. Failures and timeouts remain in the campaign grid. Replay every win.

## Baseline results

**289 of 289 planned campaigns completed across 20 scenario choices.** The released policy won 5 games and came near the objective in 12. All wins replayed over 13,781 seat steps.

[Campaign and seat tables](https://github.com/diegoami/open_imperial_conquest_lab/blob/results/runs/regional/issue-30/52508798118-1/README.md) · [Exact seeds, receipts and hashes](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/regional/issue-30/52508798118-1) · [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52508798118) · [Seven smoke games](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/regional/issue-30-smoke/52508023995-1)

## Scenario outcomes

| Scenario | Complete / planned | Wins | Near | Lost seats | Cities | Map held | Rounds |
|---|---:|---:|---:|---:|---:|---:|---:|
| china-230bc | 11/11 | 1 | 0 | 10 | 16.36 | 20.7% | 151.5 |
| china-350bc | 15/15 | 2 | 2 | 8 | 33.47 | 45.2% | 266.1 |
| classical-mediterranean | 16/16 | 1 | 0 | 9 | 118.81 | 35.6% | 266.1 |
| diadochi-301bc | 15/15 | 0 | 0 | 13 | 25.33 | 17.4% | 187.9 |
| diadochi-323bc | 15/15 | 0 | 1 | 14 | 23.47 | 16.5% | 159.7 |
| example-classical-improved | 16/16 | 0 | 3 | 0 | 51.75 | 15.5% | 100.0 |
| india-185bc | 15/15 | 0 | 0 | 11 | 24.60 | 32.8% | 222.3 |
| india-325bc | 15/15 | 1 | 0 | 11 | 20.07 | 30.9% | 217.9 |
| italy-500bc | 12/12 | 0 | 0 | 11 | 22.33 | 9.7% | 193.5 |
| italy-500bc-barbarians | 12/12 | 0 | 0 | 12 | 16.08 | 7.0% | 222.6 |
| mediterranean-218bc | 15/15 | 0 | 0 | 12 | 25.13 | 15.0% | 197.3 |
| mediterranean-270bc | 15/15 | 0 | 0 | 11 | 21.20 | 13.4% | 198.5 |
| mediterranean-270bc-faithful | 15/15 | 0 | 0 | 11 | 29.60 | 18.7% | 210.8 |
| mediterranean-270bc-improved | 15/15 | 0 | 3 | 9 | 18.87 | 11.9% | 71.2 |
| mediterranean-280bc | 15/15 | 0 | 1 | 9 | 31.73 | 20.0% | 296.5 |
| mediterranean-431bc | 15/15 | 0 | 0 | 11 | 22.20 | 15.6% | 211.7 |
| near-east-1350bc | 12/12 | 0 | 0 | 11 | 26.50 | 24.3% | 181.8 |
| near-east-750bc | 15/15 | 0 | 0 | 12 | 30.27 | 28.3% | 212.1 |
| persia-480bc | 15/15 | 0 | 1 | 13 | 21.67 | 16.4% | 193.6 |
| persia-550bc | 15/15 | 0 | 1 | 11 | 27.47 | 29.2% | 235.1 |

## Seat losses and unresolved games

The game reported 209 lost seats, with 134 unpaid, 15 attributed to unpopularity and 60 conquered. Opponent wins and deadlines are tracked separately in the records.

All registered games produced valid terminal records.

The 18 choices without mercenary templates had 130 unpaid national payroll falls. These are evidence about the national economy, and the early-purse experiment targets a different mechanism.

## Verified examples

| Scenario | Seat | Seed | Round | Cities | Verified steps | Final hash |
|---|---|---:|---:|---:|---:|---|
| china-230bc | qin | 262095248 | 201 | 79/79 | 1,485 | `f37e2c15ad1cb23759b73a352081787f25219f3a9b0512b306e115290f4afcef` |
| india-325bc | magadha | 561707061 | 428 | 65/65 | 2,737 | `6b0339e7e5550ac00ca167ef57d6a893aee6750bc3f119fc05a9c1cd070b9343` |
| classical-mediterranean | ptolemaic | 376604988 | 429 | 334/334 | 3,423 | `dea156c20c96764ce2773733f9d75a65be1c572e1a46f073e02fefeba3f180e6` |
| china-350bc | qi | 1786875930 | 449 | 74/74 | 2,373 | `c5a5de4be1b72d654b6a2720731776d337feed645ace2483ba6f158d2ef3289d` |

Each is the quickest verified win observed for its scenario in this one-start-per-seat grid. The table is for reproducing demonstrations.

## Next comparisons

Develop early-pay evidence only where mercenary wages exist. For authors of regional maps with frequent unpaid falls, test a national-budget adjustment separately from army-purse funding. Review objective-specific openings around the early-finish Improved rules before comparing them with conquest-only maps. The independent reserve remains unused.
