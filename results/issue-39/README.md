# #39 · Does a reserve under pressure protect Classical seats?

**Do not adopt C.** The 16-nation pilot failed both the seat-loss and mean-city checks. The independent confirmation phase stayed locked. The separate six-start grids for Armenia and Macedonia were registered before play to examine those two nations regardless of the pilot. They cannot overturn a failed pilot.

[Issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/39) · [Decision rule](../../RULES.md) · [Game source](https://github.com/diegoami/imperial_conquest_2/tree/91f808206565395faf80fef242d067e30eb5c4e9) · [Lab revision](https://github.com/diegoami/open_imperial_conquest_lab/commit/0ac683e981ef994297bd515d51fb8b1d01e61181)

## Method

The same native binary ran both variants in each comparison, with the human privileges of the Strategist seat, player information on both maps, Focus v3, Guard, tactical map resolution for the other nations, automatic computer peace and continued interrupted turns. C adds a precaution before training regular units. It requires debt of at least half the reported limit, an existing army at war and either a recent city loss with shrinking credit or a projected deficit against an enemy holding at least twice as many cities. The reserve protects a share of the borrowing target. It does not collect cash or change taxes.

The separate native path skips the Frontier adapter. Each worker checks the pinned data tree and the campaign header. Trace checks reject deferrals outside pressure. End causes come from the terminal observer output. Results count the final city total even when control was lost. Near means 300–333 cities at the deadline. CI repeats every win with an additional session replaying the orders. These runs exclude the four familiar diagnostic starts.

## All 16 nations · one new start each

[Plan](../../experiments/issue-39.json) · [Actions](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52795512942) · [Permanent results](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-39/52795512942-1/pilot) · [Paired endings](pilot.csv)

| Player | Wins | Near | Lost seats | Debt | Unity | Conquered | Mean cities |
|---|---:|---:|---:|---:|---:|---:|---:|
| Live | 0 | 2 | 8 | 5 | 2 | 1 | 141.94 |
| C | 0 | 2 | 9 | 6 | 2 | 1 | 134.38 |

All 32 campaigns completed. Neither arm won. C averaged 7.5625 fewer cities. Of 326 active recruitment checks, 18 deferred an order. Twelve pairs ended with identical hashes. Four changed. Rome gained 111 and Media gained 33. Celtiberia lost 16 and Bithynia lost 249. The 64 confirmation pairs remain unused.

**Bithynia, seed 73109202.** C deferred archers on turns 25, 28, 29, 32 and 33. All five decisions came from the deficit and larger-enemy rule with zero recent losses. Holdings grew from 16 to 23 cities during those turns. On turn 25 C kept 136 more talents than live. By turn 33 it had about 57,000 fielded troops against 64,000 for live. The Seleucids subsequently took several cities. C lost control through debt on round 85 with 15 towns. Live reached the deadline with 264. This trace identifies an expanding nation misclassified as under pressure. It does not establish that one particular postponed order decided the campaign.

**Armenia, seed 73109201.** Both arms lost control through debt on round 46 with seven cities. C activated six times but never deferred recruitment. Its last reported limit was 1,900 against debt of 1,714 after losing Gymnias. A projected quarterly surplus of 726 did not prevent deposition before the next payment.

**Macedonia, seed 73109210.** Both lost control through low unity on round 344 with 159 cities. C activated seven times and deferred no order. The reported credit limit remained 20,000 during the late losses. The trace shows no borrowing crisis to address.

## Additional Macedonia and Armenia starts · six new pairs each

[Plan](../../experiments/issue-39-focus.json) · [Actions](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52796329015) · [Permanent results](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-39-focus/52796329015-1/fixed) · [Paired endings](focus.csv)

| Nation | Player | Wins | Near | Lost seats | Debt | Unity | Conquered | Mean cities |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Macedonia | Live | 0 | 0 | 1 | 0 | 1 | 0 | 206.17 |
| Macedonia | C | 0 | 0 | 2 | 0 | 1 | 1 | 186.50 |
| Armenia | Live | 0 | 0 | 6 | 6 | 0 | 0 | 9.00 |
| Armenia | C | 0 | 0 | 5 | 5 | 0 | 0 | 32.67 |

All 24 campaigns completed. The automatic check for this separate set passed by two cities per game on average, with seven seat losses on each side and zero wins. The pooled figure hides an extra Macedonian conquest by an opponent. Only three of twelve final hashes changed.

**Macedonia.** On 73109307 C reached 213 instead of 181. On 73109308 Greece conquered Macedonia in round 304. Live lasted to the deadline with 150 cities. The first different turn summary was turn 24, after three recent city losses. C kept 668 extra talents despite a projected positive quarterly balance of 112. It deferred recruitment nine times that campaign. This comparison cannot isolate which later decision led to conquest. The other four Macedonian pairs ended with identical hashes. Two of those logged budget deferrals but no different turn summaries. A deferral is a skipped attempt, not proof the control could place an order.

**Armenia.** On 73109304 C first deferred on turn 34 while facing a 70-town enemy with 12 towns of its own. It kept 68 extra talents that turn. It survived to the deadline with 150 cities while live lost control through debt in round 112 with eight cities. All 40 Armenian deferrals came from this start. Five other starts ended in identical debt depositions despite the pressure condition activating. The recruitment check alone could not avert those losses.

## Decision and next question

Keep the existing Strategist. The pilot lost an additional seat, and the focus result trades a Macedonian seat for an Armenian one. No wins occurred in either comparison, so there were no winning journals to replay. All 56 records, their exact seed grids, the plan and lab revision, native policy settings, common source identity, data tree and both campaign decisions were checked against the permanent tables. This evidence does not establish a win rate.

The next diagnostic should distinguish a treasury problem with an avoidable purchase from a military collapse with no optional purchases left. Record whether the control could legally recruit, the next payment date, how much credit is exposed to threatened towns and whether a replacement army can arrive in time. Investigate low unity separately. Use fresh development seeds if the policy changes.
