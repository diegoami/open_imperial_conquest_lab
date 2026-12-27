# Sharing trials with OpenIC2

See [configuration options](PROFILES.md) for native OpenIC2 trial arms. Use the lab directly from either project. No changes are needed in OpenIC2. The [first suite](experiments/frontier.json) gives one pilot opening per nation and three reserved confirmation openings. For independent exploration, use new seeds. The OpenIC2 adapter runs **only the pilot**.

## Local run

From the lab root with Python 3.12 and .NET 10, use a checkout containing [bf327c5](https://github.com/diegoami/OpenIC2/tree/bf327c51c5cab600c2db681e3519f5661d7da2f3). Set OPENIC2_DATA to the original .dat file outside the lab. Only your local OpenIC2 process needs the original files.

```sh
git clone https://github.com/diegoami/OpenIC2.git ../OpenIC2
python build.py ../OpenIC2 --openic2
export OPENIC2_DATA="/path/to/Imperial Conquest 2.dat"
python openic2.py
```

On Windows use PowerShell to set the path.

```powershell
$env:OPENIC2_DATA = 'C:\Games\Imperial Conquest 2\Imperial Conquest 2.dat'
python openic2.py
```

The pinned [OpenIC2.Trial](https://github.com/diegoami/OpenIC2/blob/bf327c51c5cab600c2db681e3519f5661d7da2f3/src/OpenIC2.Trial/Program.cs) uses its own baseline and purse arms, all fixes, player sight, standard planning, map battles for the seat, Focus 3 and formula for others. A win must reproduce from orders with matching turn checks. Stuck, stopped or divergent runs fail. Only numerical summaries and metadata leave the local run directory if you choose to publish them. Never put the original data into Actions, issues or commits.

## Exchange format

The native adapters keep engine-specific results and replay counts in JSON Lines under their respective `tables` directories. Use `python compare.py --oic results/frontier/oic/results.jsonl --openic2 work/open-pilot/tables/results.jsonl` to compare a new OpenIC2 pilot with the published OIC pilot. The comparator refuses mixed plan digests, mismatched revisions, missing or duplicate cells and unverified wins.

The common CSV uses one row per engine, revision, arm, nation and seed. Outcome is WON, time, lost or other. Cities and turn are terminal values. Near means 300–333 cities at the deadline. Replayed is one for a verified win. OpenIC2 compares memory each turn. OIC compares game state after each seat. Do not equate step counts or pool victories between engines.

## Handoff for an OpenIC2 contributor

> Use diegoami/open_imperial_conquest_lab as the shared experiment catalogue. Read OPENIC2.md and METHODS.md. Reproduce the OpenIC2 pilot from experiments/frontier.json with your own local data. Compare native baseline and purse within OpenIC2. Keep the remaining three seeds per nation unused. For a new policy, pin the OpenIC2 revision and freeze a new plan before play. Keep player sight at both levels and normal computer rules, record wins, deadline finishes, losses and cities, and replay every win. Submit only the plan, code and aggregate or per-game results to the lab. Explain engine differences before interpreting cross-project comparisons.
