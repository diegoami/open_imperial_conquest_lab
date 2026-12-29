"""Summarize the two frozen builds, keeping every paired campaign and fleet opportunity."""
from collections import Counter
import json
from pathlib import Path
from statistics import mean, stdev
import sys


def landing(trip):
    return trip["outcome"] == "landed" and 0 <= trip["elapsed"] <= 20


def opening(trip):
    return tuple(trip[k] for k in ("army", "start", "origin", "dest", "board", "land", "goal", "delay"))


def compare(rows):
    if any(r["status"] != "complete" for r in rows):
        raise ValueError("A failed or timed-out campaign cannot enter the gate")
    left, right = ({(r["scenario"], r["seat"], r["seed"]): r for r in rows if r["policy"] == a}
                   for a in ("released", "quarterly-fleet"))
    if not left or left.keys() != right.keys() or len(left) + len(right) != len(rows):
        raise ValueError("The campaign grid is not paired")

    def summarize(games):
        fleet = Counter()
        for row in games:
            finish = row["ending"]
            if finish["winner"] == row["seat"]:
                assert row["replays"] > 0
            assert row["fleet"].get("opportunities", 0) == len(row["crossings"])
            assert row["fleet"].get("onTime", 0) == sum(map(landing, row["crossings"]))
            fleet.update(row["fleet"])
        wins = sum(r["ending"]["winner"] == r["seat"] for r in games)
        lost = sum(r["ending"]["seatFall"] in ("Unpaid", "Unpopularity", "Conquered") for r in games)
        near = sum(r["ending"]["winner"] is None and r["ending"]["victoryStatus"] == "Expired"
                   and r["ending"]["cities"] * 10 >= r["ending"]["totalCities"] * 9 for r in games)
        return dict(wins=wins, near=near, lost=lost, meanCities=mean(r["ending"]["cities"] for r in games),
                    replayed=sum(r["replays"] > 0 for r in games), steps=sum(r["replays"] for r in games),
                    falls=dict(Counter(r["ending"]["seatFall"] for r in games if r["ending"]["seatFall"])),
                    fleet=dict(fleet), onTimeShare=fleet["onTime"] / fleet["opportunities"] if fleet["opportunities"] else None)

    old, new = summarize(list(left.values())), summarize(list(right.values()))
    deltas = [right[k]["ending"]["cities"] - r["ending"]["cities"] for k, r in left.items()]
    flips = Counter((r["ending"]["winner"] == k[1], right[k]["ending"]["winner"] == k[1])
                    for k, r in left.items())
    matched = [(a[0], b[0]) for k in left
               if (a := left[k]["crossings"]) and (b := right[k]["crossings"]) and opening(a[0]) == opening(b[0])]
    city_delta = mean(deltas)
    campaign = new["wins"] >= old["wins"] and new["lost"] <= old["lost"] and city_delta >= 0
    used = new["fleet"].get("prepared-order-boarded", 0) > 0
    delivery = old["onTimeShare"] is not None and new["onTimeShare"] is not None and new["onTimeShare"] >= old["onTimeShare"]
    return dict(control=old, candidate=new, pairs=len(left), cityDelta=city_delta,
                citySE=stdev(deltas) / len(deltas)**0.5 if len(deltas)>1 else None,
                winsGained=flips[False, True], winsLost=flips[True, False], campaign=campaign, advancesUsed=used,
                delivery=delivery, qualifies=campaign and used and delivery,
                firstMatched=len(matched), controlFirstOnTime=sum(landing(a) for a, _ in matched),
                candidateFirstOnTime=sum(landing(b) for _, b in matched))


if __name__ == "__main__":
    rows = [json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
    names = list(dict.fromkeys(r["seat"] for r in rows))
    print(json.dumps(compare(rows) | {"nations": {name: compare([r for r in rows if r["seat"] == name])
                                                  for name in names}}, indent=2))
