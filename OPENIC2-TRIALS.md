# Large trials of OpenIC2

`openic2_trial.py` compares any pinned commits and options of [OpenIC2](https://github.com/diegoami/OpenIC2), with as many games as the question needs. The shared pilot with one game per nation stays in `openic2.py`, see [OPENIC2.md](OPENIC2.md). [The rules](RULES.md) apply to both.

## Results

| Trial | Games | Outcome |
|---|---:|---|
| [pay](results/openic2/pay/README.md): the decision layer pays mercenaries ahead, for every nation | 1,980 | Passed: 107 wins to 100, 183 lost seats to 184, +2.0 cities. No better than always paying. To go into OpenIC2 |
| [council](results/openic2/council/README.md): a decision layer weighs fleets, taxes and home defence | 1,320 | Passed: 97 wins to 86, 183 lost seats to 208, +6.4 cities. In OpenIC2 since 0.1.6 |
| [finance](results/openic2/finance/README.md): credit kept for three towns, steady tax | 1,320 | Not in OpenIC2: fewer nations fall to debt, but as many are lost and fewer games are won |
| [rescue](results/openic2/rescue/README.md): armies in danger join another or fight | 1,980 | Joining and fighting is in OpenIC2 |
| [Version 5: caution, specialised armies, purses](https://github.com/diegoami/OpenIC2/blob/f7dd73a/docs/strategist-v5.md) ([games](https://github.com/diegoami/OpenIC2/blob/f7dd73a/docs/strategist-v5.tsv)) | 3,906 | Only filled purses, for Carthage, Seleucid and Ptolemaic |
| [Search for games to watch](https://github.com/diegoami/OpenIC2/blob/f7dd73a/docs/strategist-search-fixed.tsv) | 1,440 | No comparison: it picks the best game of 90 for each nation |

The last two were played before the lab and stay in OpenIC2.

## How many games

Two versions that start from the same nation and seed end about 74 cities apart, up or down (one standard deviation, 660 pairs of *rescue*). Chance alone therefore moves the mean difference by about

| Pairs | 6 | 44 | 220 | 660 |
|---|---:|---:|---:|---:|
| Cities, one standard error | 30 | 11 | 5 | 3 |

44 games showed 17% fewer armies destroyed with *join*, and 660 games showed 7%. Six pairs find crashes and show whether the new behaviour happens. They cannot tell whether a version plays better or worse, unless the difference is enormous.

## Run one

It needs Python 3.12, .NET 10 and your own original game file, so a campaign needs a local run or [private CI](CI.md#openic2). Public CI verifies the archived tables. Copy a plan in `experiments/openic2/`, change it, and commit it before the first game.

```sh
export OPENIC2_DATA="/path/to/Imperial Conquest 2.dat"
python openic2_trial.py build experiments/openic2/NAME.json --checkout ../OpenIC2
python openic2_trial.py run experiments/openic2/NAME.json --jobs 4
python openic2_trial.py report experiments/openic2/NAME.json --results results/openic2/NAME
```

Run the same command again to resume. A plan that changed since its first game is refused, and so is a win that does not replay. Only the tables are published; logs stay in `work/`.

A plan names its arms, each with a commit and its options for `OpenIC2.Trial`, the control and the candidate, the nations, and the first and last seed. `nationOptions` apply to a nation in every arm. An army counts as gone when it has no men left, whether it was destroyed or deserted.
