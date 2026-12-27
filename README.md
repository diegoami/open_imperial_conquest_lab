# Open Imperial Conquest Lab

Headless, paired campaign trials for [Open Imperial Conquest](https://github.com/diegoami/imperial_conquest_2) and [OpenIC2](https://github.com/diegoami/OpenIC2). Inspired by [Borg zoo](https://github.com/diegoami/borg-zoo). Each trial freezes the specimen, rules, predictions and seeds before play. Both engines use a human seat without the computer morale bonus, standard planning, player reports for campaign and battle, Focus v3, and formula battles between computer nations.

[Trial definition](experiments/frontier.json) · [OpenIC2 handoff](OPENIC2.md) · [How to read the measurements](METHODS.md) · [Large OpenIC2 trials](OPENIC2-TRIALS.md)

[Configure alternative behaviours](PROFILES.md) · [Runnable JSON example](experiments/smoke.json)

## Propose an experiment

[Open an experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/new?template=experiment.yml) · [Decision rule](RULES.md) · [Session instructions](AGENTS.md)

Better human-like decisions qualify on equal campaign results. Demonstrate the behaviour and check for regressions. The first Frontier pilot below retains its historical decision rule.

Issues opened by the repository owner enter the queue automatically. For other authors, the owner applies the **experiment** label. A separate Codex task checks the queue hourly and works on one experiment at a time. [View the queue](https://github.com/diegoami/open_imperial_conquest_lab/issues?q=is%3Aissue+is%3Aopen+label%3Aexperiment%3Aqueued). This task is configured in the owner's account and does not transfer to forks.

## First shared pilot

[Open Imperial Conquest tables and calibration](results/frontier/oic/README.md) · [OpenIC2 tables](results/frontier/openic2/README.md) · [30 campaigns as CSV](docs/campaigns.csv) · [Findings](METHODS.md#first-pilot-findings)

Six nations, one pilot seed each. All three victories verified by replay. The movement package failed the registered comparison and stays out of live play.

| Engine | Arm | Wins | Near | Lost seats | Mean cities |
|---|---|---:|---:|---:|---:|
| Open Imperial Conquest | Stock | 0 | 3 | 1 | 243.83 |
| Open Imperial Conquest | Local payments | 1 | 2 | 0 | 285.17 |
| Open Imperial Conquest | Local payments and guard | 1 | 0 | 1 | 235.50 |
| OpenIC2 | Baseline | 0 | 2 | 1 | 244.00 |
| OpenIC2 | Purse | 1 | 1 | 1 | 231.17 |

## [Campaigns on GitHub Actions](CI.md)

Push a reviewed `experiments/issue-N.json` plan to main to run the pilot and eligible confirmation games on CI. [Manual dispatch](https://github.com/diegoami/open_imperial_conquest_lab/actions/workflows/compare.yml) also accepts committed plans. [Permanent tables](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs) are separate from 30-day raw artifacts. Public CI audits OpenIC2 archives. Its data-dependent games need the private workflow.

## Run locally

Requires Git, Python 3.12 and .NET 10. Run commands from the lab root. The game checkout can be on any branch containing the pinned commit. The builder exports the commit into an empty work directory and instruments only the exported copy.

```sh
git clone https://github.com/diegoami/imperial_conquest_2.git ../imperial_conquest_2
python -m unittest -v
python lab.py plan
python build.py ../imperial_conquest_2
python lab.py run --jobs 4
python lab.py report
```

Find the tables under `work/pilot/tables`. Completed cells are separate directories. Repeat the run command to resume. Each win is rerun with a second session replaying the recorded orders, checking state, output and termination at each seat step. A divergent winner cannot become a completed cell. A failed or partial grid cannot pass the comparison.

Only after a passing pilot, use `python lab.py run --phase confirm` then `python lab.py report --phase confirm`. The runner checks the completed pilot before playing the independent seeds. No automatic promotion to either game.

For a new experiment, copy the JSON under `experiments/`, remove the old gate field, replace the seeds and prediction, specify the observable behaviour and counterexample, and commit before running. Pass the same `--experiment experiments/name.json` to each command. Use a fresh output directory for each trial, with sibling `pilot` and `confirm` directories. If you change source or hooks, move the previous export aside before rebuilding. Historical results stay in versioned directories. Never add game data, saves, raw builds or decompiler output.

## Compare the two projects

Use [the OpenIC2 instructions](OPENIC2.md) to run that engine privately with your own original data file. After both pilot grids finish, run `python compare.py`. Open `work/site/index.html` or read `work/site/campaigns.csv`. The lab matches the nation and integer seed labels and reports the native strategies separately. Random streams, rules and seat implementations differ. A single nation's opening is an example, not a strength ranking.
