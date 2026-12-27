# Open Imperial Conquest Lab

Headless, paired campaign trials for [Open Imperial Conquest](https://github.com/diegoami/imperial_conquest_2) and [OpenIC2](https://github.com/diegoami/OpenIC2). Inspired by [Borg zoo](https://github.com/diegoami/borg-zoo). Each trial freezes the specimen, rules, predictions and seeds before play. Both engines use a human seat without the computer morale bonus, standard planning, player reports for campaign and battle, Focus v3, and formula battles between computer nations.

[Trial definition](experiments/frontier.json) · [OpenIC2 handoff](OPENIC2.md) · [How to read the measurements](METHODS.md)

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

For a new experiment, copy the JSON under `experiments/`, replace the seeds and prediction, and commit before running. Pass the same `--experiment experiments/name.json` to each command. Use a fresh output directory for each trial, with sibling `pilot` and `confirm` directories. If you change source or hooks, move the previous export aside before rebuilding. Historical results stay in versioned directories. Never add game data, saves, raw builds or decompiler output.

## Compare the two projects

Use [the OpenIC2 instructions](OPENIC2.md) to run that engine privately with your own original data file. After both pilot grids finish, run `python compare.py`. Open `work/site/index.html` or read `work/site/campaigns.csv`. The lab matches the nation and integer seed labels and reports the native strategies separately. Random streams, rules and seat implementations differ. A single nation's opening is an example, not a strength ranking.
