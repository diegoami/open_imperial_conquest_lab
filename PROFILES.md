# Configuring behaviour experiments

Use [smoke.json](experiments/smoke.json) to check the plumbing on a known Media opening. This pilot has no confirmation seeds. For a real comparison, save a new JSON file in `experiments/`. Use the same game and build for every arm. Choose meaningful names. The runner resolves each name to switches and thresholds before loading a campaign. The game has no new player settings.

For example, replace the control, candidate, arms and profiles in the sample with the following fields to test two mission changes separately. Keep the same payment rule in every arm.

```json
{
  "control": "town-only",
  "candidate": "protect-hiring",
  "arms": ["town-only", "protect-hiring", "protect-boarding", "both-missions"],
  "profiles": {
    "town-only": {"localPayments": true},
    "protect-hiring": {"localPayments": true, "protectRecruiters": true},
    "protect-boarding": {"localPayments": true, "protectFerries": true},
    "both-missions": {
      "localPayments": true, "protectFerries": true, "protectRecruiters": true,
      "immediateJoin": true, "counterattack": true, "counterWin": 0.45
    }
  },
  "openic2": ["baseline", "purse"]
}
```

All arms enter the pilot on the first seed for each nation. Only the named candidate and control use the remaining seeds, after the pilot passes. Pick the candidate before play. The comparison table includes the exploratory alternatives. Keep a balanced list of unique positive integer seeds per nation. Record the prediction, evidence and counterexample in the plan. Follow [RULES.md](RULES.md).

| OIC option | Default | Effect |
|---|---|---|
| localPayments | false | Require an eligible adjacent town for direct treasury transfers. |
| earlyPayments | false | After marching, top up mercenary purses beside an eligible town using one quarter of wages plus 20, up to 1,000 talents. Keep the existing quarter-end pay pass. |
| observeMercenaryPay | false | Count end-of-turn pay opportunities, transfer outcomes and amounts. Apply to both arms of a pay trial. |
| siegeProjection | false | Check the projected post-siege force on immediate attack squares. |
| siegeSurvival | 0.55 | Minimum forecast defensive victory chance for siege projection. |
| siegeRetention | 0.25 | Minimum expected fraction retained for siege projection. |
| protectRecruiters | false | Interrupt a threatened hiring party before its normal route. |
| protectFerries | false | Interrupt a threatened land army before its ferry assignment. |
| heavyInfantrySchedule | false | Train two heavy infantry battalions and one archer battalion in that order. Wait when the next order cannot be afforded. |
| archerReplacement | off | Replace every fourth affordable scheduled archer with `heavy`, `light-6000`, `light-8000`, `light-10000`, `light-12000` or `light-15000`. Count successful orders and fall back to archers if the replacement cannot be ordered. |
| budgetAwareRecruitment | false | Rank all standard battalion types by strength, current budget, projected pay, training mix and estimated mobilization burden. Use this on a separate arm from the fixed recruitment policies. |
| fieldStrengthOverride | false | Replace a scheduled archer with a standard heavy infantry battalion when the same budget allows it and the field forecast favours heavy infantry for a threatened army that can already take its target. |
| observeFieldOverride | false | Record evaluation outcomes and projected field benefit. Apply to both arms of a field-strength trial. |
| councilFleets | false | Prepare a useful crossing before the local front is finished. |
| councilTax | false | Lower a planned high tax when the likely benefit to exposed towns outweighs the revenue cost. |
| councilDefence | false | Divert one suitable army toward a visible threat to towns when the likely protection benefit outweighs delayed conquest. |
| observeCouncil | false | Log candidate decisions, the pre-decision situation, and fleet milestones and waits. |
| observeRecruitment | false | Count standing recruit orders, hiring and observed army composition. Apply it to both arms of a recruiting trial. |
| recoverFieldArmies | false | Let an exposed field army make an immediate safe merge or move beside an owned town for standard hiring. |
| observeRecovery | false | Count threatened field armies, available recovery options, completed recoveries and subsequent mission activity. Apply it to both arms of a recovery trial. |
| immediateJoin | true | Allow an interrupted party to join a compatible spent army immediately. |
| counterattack | true | Allow a trapped interrupted party to try a counterattack. |
| counterWin | 0.35 | Minimum chance for that counterattack, which must also improve expected retention. |

Use JSON booleans, numeric probabilities between 0 and 1, and the listed strings for `archerReplacement`. Omitted keys use [the defaults](profiles.py). No profile inherits from the control. Thresholds affect their named behaviours only. The strategy code lives in [Frontier.cs](adapter/Frontier.cs). Add a new decision there and register its option in profiles.py. Rebuild for a code change. Changing only the JSON requires no rebuild for the same pinned revision.

The independent OpenIC2 adapter takes exactly two native arms from `baseline`, `purse`, `caution`, `roles`, `both`, `specialists`, `combined`, `zero` and `one`. It calls the pinned OpenIC2.Trial executable. The OIC switches do not alter OpenIC2. Never pool scores between engines.

## Commands

```sh
python lab.py plan --experiment experiments/smoke.json
python build.py ../imperial_conquest_2 --experiment experiments/smoke.json
python lab.py run --experiment experiments/smoke.json --output work/smoke/pilot
python lab.py report --experiment experiments/smoke.json --output work/smoke/pilot
```

For a question that needs many games, add `"fixed": true` to the plan and use `--phase fixed`, or dispatch it on [CI](CI.md) with 16 shards. Control and candidate then play every seed, and no pilot decides whether to go on. Six pairs leave a standard error of 30 to 40 cities. Choose the number of games before play and do not stop early. See [guard-large.json](experiments/guard-large.json).

For experiments with fresh confirmation seeds use the same commands for run and report with `--phase confirm --output work/NAME/confirm` alongside `work/NAME/pilot`. The output path must be fresh when a configuration changes. Resume checks the plan and code digests. The resolved policy travels with each primary and replay header and each OIC result. Historical Frontier records predate profile receipts.

## Passenger scheduling (#23)

`observeCrossings` records pre-assignment opportunities, wait reasons, disembarkations and treasury charges for each arm. `rendezvous` enables passenger-specific timing for ordinary long ferry routes. Both default off. Use the profiles in the [frozen development grid](results/issue-23/development.json) to compare against early Guard and the independent #17 fleet benchmark.

`serviceOnArrival` (#26, default off) checks an assigned empty long-route ferry after normal docking and services it during passenger approach when there is time to return. It adds no movement order.
