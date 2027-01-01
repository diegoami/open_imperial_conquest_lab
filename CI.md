# Running experiments on CI

[Paired campaigns](https://github.com/diegoami/open_imperial_conquest_lab/actions/workflows/compare.yml) · [Permanent reports](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs) · [Queue an experiment](https://github.com/diegoami/open_imperial_conquest_lab/issues/new?template=experiment.yml)

## Issue to report

1. An owner-opened issue or the owner's **experiment** label queues a request. The separate experiment session checks hourly. Issue text describes the question. No issue content is executed by a runner.
2. The session follows [RULES.md](RULES.md) and [PROFILES.md](PROFILES.md). It commits **one** reviewed OIC plan named `experiments/issue-N.json` on main, where N is the issue number. The push starts the paired pilot. Further edits to that plan trigger a new run. Reserve fresh seeds for changed policies. Pull requests validate code, plans and archived OpenIC2 tables without launching games.
3. CI resolves the pinned game commit. Workers build the same lab revision against that commit on GitHub-hosted Ubuntu. Each campaign belongs to one shard. Each worker runs up to two games concurrently. Wins are replayed from orders against a second session. A failure or missing result prevents publication of a complete comparison.
4. The collector downloads all cells, checks the exact grid and generates the paired report. Automatic issue runs advance only when the pilot passes and the plan has confirmation seeds. Each confirmation worker checks the full pilot again. A failed campaign check is a valid experiment result. CI success alone says nothing about adoption.
5. The publish job appends summaries to `results` branch `runs/PLAN/RUN_ID-ATTEMPT/pilot/` and, when run, `confirm/`. Each has the exact JSON plan, lab commit, results with terminal hashes, defence CSV, decision and Markdown report. See the run summary for the permanent link. Raw logs and order journals are separate Actions artifacts retained for 30 days.
6. The session checks both the exact run and its published records. It saves the behaviour analysis and links under `results/issue-N/` on main and updates the issue labels. No automatic changes to either game.

## Manual or larger runs

Select **Run workflow** on main or use GitHub CLI. Only pass committed plans. Choose 1–16 shards, limited to the number of cells, with at most eight simultaneous jobs. For example, to exercise a known win without consuming holdouts:

```sh
gh workflow run compare.yml --ref main -f experiment=experiments/replay-check.json -f shards=2 -f confirm=false
gh run list --workflow compare.yml --event workflow_dispatch
```

A plan with `"fixed": true` plays control and candidate on every seed in one phase and has no confirmation. Its report goes to `fixed/`. Dispatch it with 16 shards.

Set `confirm=true` to run a passing pilot and its reserved phase. The default manual plan is a two-game smoke check. Changes to the adapter, game runner, CI planner or comparison workflows on main also trigger that smoke check. Neither infrastructure check is evidence for a new policy. Merging several issue plans in one push is refused. Dispatch each separately instead.

## OpenIC2

Public CI loads the large trial definitions, checks archived TSV grids and regenerates their reports. Historical imports retain their original replay caveats. The original game data must never be published or attached to the public runner.

For data-dependent campaigns use [the private workflow](.github/workflows/openic2-private.yml) on a **private** trusted mirror. It deliberately skips public repositories. Use a dedicated Linux runner labelled `openic2-data` with Python 3.12, Git, .NET 10, and runner-local environment variables `OPENIC2_DATA` (the owner's file outside the checkout) and `OPENIC2_CHECKOUT` (a trusted checkout with the pinned revisions). Only the owner on main can dispatch. Supply a reviewed `experiments/openic2/NAME.json` with replay enabled. The historical rescue plan disables replay and cannot be dispatched unchanged. Only the two report files are uploaded to the private run. Review them before sharing numerical results. No runner or data is provisioned by this repository.

## Fixed comparisons with several arms

A fixed plan plays every listed arm on every seed. The control and candidate determine the primary campaign check. Other arms are diagnostic. Automatic pushes allocate four to sixteen shards, targeting at most 120 campaigns each up to that limit. The limit on concurrent workers remains eight. Manual runs use the requested shard count. See [the Guard component study](results/issue-6/README.md).

## Released regional campaigns

[Regional campaigns](https://github.com/diegoami/open_imperial_conquest_lab/actions/workflows/regional.yml) runs a committed plan from `experiments/regional/` on main. These trials use the released Strategist and its native Guard. The separate adapter adds receipts to the experiment executable. The regular Paired campaigns workflow still uses the original lab adapter.

The plan pins the game commit and its data tree. Each campaign records scenario, rules, seat, seed, policy and the digests of the scenario, rules and world inputs. All wins get a second run with order replay. The tables record failures and timeouts explicitly. Permanent records appear under `runs/regional/PLAN/RUN_ID-ATTEMPT` on the results branch.

## Classical campaign trials

Native `campaignTrials` plans use the Paired campaigns workflow and pin the remake's source revision and data tree. They use the remake's tune format and record the fully resolved strategist settings. All campaigns, including non-wins and two-seat games, replay their recorded campaign orders through a second process. Their journals stay in ignored local work directories and are excluded from public CI uploads.

- [Classical survival openings](experiments/classical-survival.json) pairs standard, guarded and survival profiles on development starts. The 16 fresh seeds are reserved for confirmation under the normal pilot gate.
- [Classical two-seat starts](experiments/classical-pairs.json) runs normal diplomacy, joint alliance and an AI-led ally on two fresh seeds per pair. Its two-seat profiles match. The paired gate uses the first seat. Read both seats' results and the alliance-break rounds before drawing conclusions.

After both plans are reviewed and on main, use the normal dispatch path:

```sh
gh workflow run compare.yml --ref main -f experiment=experiments/classical-survival.json -f shards=16 -f confirm=true
gh workflow run compare.yml --ref main -f experiment=experiments/classical-pairs.json -f shards=16
```

For a local diagnostic, build the selected plan with `python3 build.py ../imperial_conquest_2 --experiment PLAN` and use the standard run and report commands, with a new output directory. Use the exact Actions result and permanent published table for a score.
