"""Run a pinned OpenIC2 two-seat pilot with the original data kept local."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from openic2_trial import FIXED, LOST, build

PAIR_SEAT = re.compile(r"^    (\w+) (WON|time|lost|stopped) turn (\d+) cities (\d+) peak (\d+) \| (.*)$", re.M)
SOLO_SEAT = re.compile(r"^(\w+) \d+ focus3 (WON|time|lost|stopped) turn (\d+) cities (\d+) peak (\d+) .*? \| (.*)$", re.M)
PAIR_REPLAY = re.compile(r"^    replay matched (\d+) seat turns and the opening$", re.M)
SOLO_REPLAY = re.compile(r"played again from the record: the same in all (\d+) turns")


def play(executable, data, case, seed, solo, joint_alliance):
    nations = case["nations"][:1] if solo else case["nations"]
    seats = ["--nations", nations[0], "--verify-all"] if solo else ["--scenario", case["scenario"]]
    rule = ["--joint-alliance"] if joint_alliance else []
    result = subprocess.run(
        ["dotnet", str(executable), str(data), *seats, "--seeds", str(seed), *FIXED,
         "--fixes", "all", "--arm", "survival", "--planning", case["planning"], "--verify", *rule],
        text=True, capture_output=True, timeout=900,
    )
    mode = "solo" if solo else "joint" if joint_alliance else "pair"
    label = case["scenario"], seed, mode
    if result.returncode:
        raise RuntimeError(f"{label} exited with code {result.returncode}: {result.stderr.splitlines()[:1]}")
    outcomes = (SOLO_SEAT if solo else PAIR_SEAT).findall(result.stdout)
    replay = (SOLO_REPLAY if solo else PAIR_REPLAY).search(result.stdout)
    if [outcome[0] for outcome in outcomes] != nations or not replay or any(outcome[1] == "stopped" for outcome in outcomes):
        raise ValueError(f"{label} did not finish and replay with the expected seats")
    print(f"{label} finished and replayed", file=sys.stderr)
    return [
        (*label, nation, result, turn, cities, peak, replay[1],
         next((cause for words, cause in LOST.items() if words in reason), "other") if result == "lost" else "none")
        for nation, result, turn, cities, peak, reason in outcomes
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path, help="TSV file for the numerical results")
    parser.add_argument("--jobs", type=int, default=3)
    args = parser.parse_args()
    data = Path(os.environ["OPENIC2_DATA"]).resolve()
    spec = json.loads(args.plan.read_text())
    revision = spec["revision"]
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        parser.error("Pin a full OpenIC2 revision.")
    joint_alliance = spec.get("jointAlliance", False)
    if joint_alliance and any(case["solo"] for case in spec["cases"]):
        parser.error("Use a two-seat plan to enable joint alliances.")
    build(args.checkout, revision)
    executable = Path("work/openic2") / revision / "OpenIC2.Trial.dll"
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        trials = [
            pool.submit(play, executable, data, case, seed, solo, joint_alliance)
            for case in spec["cases"] for seed in case["seeds"] for solo in (False, True) if not solo or case["solo"]
        ]
        rows = [row for trial in trials for row in trial.result()]
    with args.output.open("w", newline="") as file:
        output = csv.writer(file, delimiter="\t", lineterminator="\n")
        output.writerow("scenario seed mode nation result turn cities peak replayedTurns lostBy".split())
        output.writerows(rows)


if __name__ == "__main__":
    main()
