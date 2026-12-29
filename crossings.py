"""Reconstruct passenger episodes from pre-assignment receipts, never from successes alone."""
from collections import Counter

WINDOW = 20


def episodes(events):
    opened = {}
    records = []
    metrics = Counter()
    for turn, key, kind, *v in events:
        turn = int(turn)
        if key == "expense":
            metrics["spend-" + kind] += int(v[0])
        elif key == "choice":
            metrics["schedule-" + kind] += 1
        elif key == "eta":
            continue
        elif kind == "start":
            if key in opened:
                raise ValueError("overlapping demand")
            origin, dest, board, land, goal, delay = v
            row = dict(army=key, start=turn, origin=origin, dest=dest, board=board,
                       land=land, goal=goal, delay=int(delay), outcome="unfinished", waits={})
            records.append(row)
            opened[key] = row
        elif kind == "wait":
            waits = opened[key]["waits"]
            waits[v[0]] = waits.get(v[0], 0) + 1
        elif kind in ("abandoned", "landed"):
            row = opened.pop(key)
            row.update(elapsed=turn-row["start"], outcome=kind)
        else:
            raise ValueError(kind)
    for r in records:
        metrics["opportunities"] += 1
        metrics[r["outcome"]] += 1
        timely = r["outcome"] == "landed" and r["elapsed"] <= WINDOW
        metrics["onTime"] += int(timely)
        metrics["capped"] += r["elapsed"] if timely else WINDOW+1
        if r["outcome"] == "landed":
            metrics["elapsed"] += r["elapsed"]
        for reason, turns in r["waits"].items():
            metrics["wait-" + reason] += turns
    return records, metrics
