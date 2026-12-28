"""Summarize paired campaign records by the pinned scenario's opening position."""

import argparse
import json
from collections import Counter
from pathlib import Path
from statistics import mean, stdev


def groups(world):
    town_counts = Counter(city["owner"] for city in world["cities"])
    opening = {nation["id"]: (town_counts[nation["id"]], nation["treasury"], nation["unity"])
               for nation in world["nations"]}
    return {
        "towns < 20": lambda n: opening[n][0] < 20,
        "towns >= 20": lambda n: opening[n][0] >= 20,
        "cash < 1000": lambda n: opening[n][1] < 1000,
        "cash >= 1000": lambda n: opening[n][1] >= 1000,
        "unity < 700": lambda n: opening[n][2] < 700,
        "unity >= 700": lambda n: opening[n][2] >= 700,
    }


def compare(rows, left, right, includes):
    arms = [{(r["nation"], r["seed"]): r for r in rows if r["arm"] == arm and includes(r["nation"])}
            for arm in (left, right)]
    if arms[0].keys() != arms[1].keys():
        raise ValueError(f"Unmatched rows for {left} and {right}")
    if not arms[0]:
        return None
    outcomes = [tuple(sum(test(r) for r in arm.values()) for test in (
        lambda r: r["winner"] == r["nation"],
        lambda r: r["ending"].startswith("The Strategist lost control"),
    )) for arm in arms]
    delta = [arms[1][k]["cities"] - r["cities"] for k, r in arms[0].items()]
    error = stdev(delta) / len(delta) ** 0.5 if len(delta) > 1 else None
    return len(delta), outcomes[0], outcomes[1], mean(delta), error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("world", type=Path)
    parser.add_argument("results", type=Path)
    parser.add_argument("control")
    parser.add_argument("candidate")
    args = parser.parse_args()
    world = json.loads(args.world.read_text())
    rows = [json.loads(line) for line in args.results.read_text().splitlines()]
    filters = groups(world)
    for nation in sorted({r["nation"] for r in rows}):
        filters[nation] = lambda name, nation=nation: name == nation
    print("stratum\tpairs\tcontrol wins/losses\tcandidate wins/losses\tmean city delta\tSE")
    for key, include in filters.items():
        result = compare(rows, args.control, args.candidate, include)
        if result is None:
            continue
        size, left, right, delta, error = result
        error_cell = "" if error is None else f"{error:.2f}"
        print(f"{key}\t{size}\t{left[0]}/{left[1]}\t{right[0]}/{right[1]}\t{delta:+.2f}\t{error_cell}")


if __name__ == "__main__":
    main()
