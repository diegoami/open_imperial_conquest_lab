# Issue 26 · Service after docking

[Request](https://github.com/diegoami/open_imperial_conquest_lab/issues/26) · [Development seeds](development.json) · [Sealed confirmation seeds](confirmation.json)

Follow [#23](../issue-23/README.md) with one change to current scheduling. All planning and construction, the ordinary dock order and passenger selection remain unchanged. After the ordinary dock attempt, re-read an empty assigned long-route ship. If a safe approaching passenger is still beyond boarding range and the ship is already at or next to a home port, service it before the next turn. No extra movement or detour. Exclude straits, strike missions, ships with cargo, ships needing neither service and any passenger within seven march cost. Require enough estimated travel slack for the return and ordinary credit reserve for repairs. Use the existing orders. Measure actual changes, not just accepted requests.

Six fresh starts per nation on eleven nations. Confirmation uses forty separate starts per nation only if development qualifies. The pre-assignment opportunity definition, 20-round window and treatment of unfinished trips are unchanged from #23. Compare the first common opportunity separately. Require positive measured service, strictly fewer repair plus supply waits per opportunity, no lower on-time landing rate, no fewer wins or total cities and no more seats lost. No minimum gain. Replay all wins, report per nation and review any concentrated harm. These are development and conditional confirmation criteria. No change to live play.

## Development decision

**Keep the current scheduler.** [CI](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52492370724) completed all 132 campaigns at [717d274](https://github.com/diegoami/open_imperial_conquest_lab/commit/717d27442248874b46d519d7a74b18d65e0514f1). All 15 wins replayed over 49,030 steps. See the [per-nation tables](development.md) and [permanent run records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-26/52492370724-1/fixed).

Early servicing improved stores or condition in 489 of 640 windows. Repair waits fell from 158 to 74, but supply waits rose from 378 to 577. Combined waits rose from 1.79 to 2.48 per opportunity. Ptolemaic games went from 2.19 to 4.01. Direct fleet spending rose from 636,199 to 653,445.

The share landing within 20 rounds rose from 86/299 (28.8%) to 84/262 (32.1%). There were fewer opportunities and two fewer on-time landings. Across the 30 identical first opportunities the count rose from five to seven. We kept abandoned and unfinished crossings in both denominators. The small matched sample leaves substantial uncertainty.

Wins fell from eight to seven (two unique to control and one unique to service). Lost seats rose from 21 to 22. Mean cities went from 181.83 to 182.08, a paired change of +0.24 ± 1.06 standard error using unrounded counts. Service waits, wins and losses failed the frozen checks. The 440 confirmation starts remain unused.

**Next experiment proposed.** Isolate advance repairs alone, leaving supply timing unchanged. Track whether the same ferry that received repairs boards the intended passenger and whether a supply wait then replaces a repair wait. The recorded blocker can change even when no round was saved. Keep on-time landings and campaign checks.

To reproduce the tables from the archived file, run this from the lab root with Python 3.12.

```sh
python results/issue-23/analyse.py development results.jsonl service
```
