"""Summarize the frozen early-pay comparison from the published campaign grid."""
from collections import Counter
import json
from pathlib import Path
from statistics import mean, stdev
import sys


def compare(rows):
    if any(row["status"] != "complete" for row in rows):
        raise ValueError("A failed or timed-out campaign cannot enter the gate")
    left, right = ({(r["scenario"], r["seat"], r["seed"]): r for r in rows if r["policy"] == a}
                   for a in ("released", "early-pay"))
    if not left or left.keys() != right.keys() or len(left) + len(right) != len(rows):
        raise ValueError("The campaign grid is not paired")

    def summarize(games):
        payments = Counter()
        for row in games:
            finish = row["ending"]
            if finish["winner"] == row["seat"]:
                assert row["replays"] > 0
            payments.update(row["payments"])
        wins = sum(r["ending"]["winner"] == r["seat"] for r in games)
        falls = Counter(r["ending"]["seatFall"] for r in games if r["ending"]["seatFall"] in ("Unpaid", "Unpopularity", "Conquered"))
        rounds = sum(r["ending"]["round"] for r in games)
        return dict(wins=wins, lost=sum(falls.values()), meanCities=mean(r["ending"]["cities"] for r in games),
                    replayed=sum(r["replays"] > 0 for r in games), steps=sum(r["replays"] for r in games),
                    falls=dict(falls), rounds=rounds, payments=dict(payments),
                    desertedPer100Rounds=100 * payments["deserted-amount"] / rounds if rounds else None)

    old, new = summarize(list(left.values())), summarize(list(right.values()))
    deltas = [right[k]["ending"]["cities"] - r["ending"]["cities"] for k, r in left.items()]
    flips = Counter((r["ending"]["winner"] == k[1], right[k]["ending"]["winner"] == k[1]) for k, r in left.items())
    city_delta = mean(deltas)
    campaign = new["wins"] >= old["wins"] and new["lost"] <= old["lost"] and city_delta >= 0
    payroll = (new["payments"].get("accepted", 0) > 0 and old["desertedPer100Rounds"] is not None
               and new["desertedPer100Rounds"] is not None
               and new["desertedPer100Rounds"] < old["desertedPer100Rounds"])
    return dict(control=old, candidate=new, pairs=len(left), cityDelta=city_delta,
                citySE=stdev(deltas) / len(deltas)**0.5 if len(deltas)>1 else None,
                winsGained=flips[False, True], winsLost=flips[True, False], campaign=campaign,
                payroll=payroll, qualifies=campaign and payroll)


if __name__ == "__main__":
    rows = [json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
    names = list(dict.fromkeys(r["scenario"] for r in rows))
    print(json.dumps(compare(rows) | {
        "scenarios": {name: compare([r for r in rows if r["scenario"] == name]) for name in names},
        "seats": {name: {seat: compare([r for r in rows if r["scenario"] == name and r["seat"] == seat])
                          for seat in dict.fromkeys(r["seat"] for r in rows if r["scenario"] == name)}
                  for name in names}}, indent=2))
