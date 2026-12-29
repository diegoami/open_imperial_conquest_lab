"""Validate the exact grid before reporting any paired outcomes."""

import csv, json, math, statistics as st
from collections import Counter
from pathlib import Path


def stats(rows):
    return (
        sum(r["winner"] == r["nation"] for r in rows),
        sum(
            r["victoryStatus"] == "Expired" and 300 <= r["cities"] <= 333 for r in rows
        ),
        sum(r["ending"].startswith("The Strategist lost control") for r in rows),
        st.mean(r["cities"] for r in rows),
        *(
            sum(r["metrics"].get(k, 0) for r in rows)
            for k in ["caught", "lostAttacking", "deserters", "fieldMen"]
        ),
    )


# Only this exact published plan keeps the original superiority requirement.
FRONTIER_PLAN = "fbcea795ef73963ba0a3109d4f91aaa4fda0e405e2e64893fa15295ed32d1cb1"


def pair(rows, control, variant, confirm=False, *, historical=False):
    left = {(r["nation"], r["seed"]): r for r in rows if r["arm"] == control}
    right = {(r["nation"], r["seed"]): r for r in rows if r["arm"] == variant}
    if len(left) + len(right) != sum(r["arm"] in (control, variant) for r in rows):
        raise ValueError("Duplicate observations")
    if left.keys() != right.keys() or not left:
        raise ValueError("Unpaired observations")
    diffs = [right[k]["cities"] - x["cities"] for k, x in left.items()]
    a, b = stats(list(left.values())), stats(list(right.values()))
    flips = Counter(
        (x["winner"] == x["nation"], right[k]["winner"] == x["nation"])
        for k, x in left.items()
    )
    delta = st.mean(diffs)
    lower = (
        delta - 2.11 * st.stdev(diffs) / math.sqrt(len(diffs))
        if len(diffs) > 1
        else None
    )
    historical_pass = (
        (b[0] > a[0] and b[2] <= a[2] and lower is not None and lower > 0)
        if confirm
        else (b[0] >= a[0] and b[2] <= a[2] and delta > 0)
    )
    flags = []
    if b[0] < a[0]:
        flags.append("fewer wins")
    if b[2] > a[2]:
        flags.append("more lost seats")
    if delta < 0:
        flags.append("lower mean cities")
    return dict(
        **(
            {}
            if historical
            else {
                "policy": "non-regression",
                "review": flags,
                "behaviourReviewRequired": True,
            }
        ),
        pairs=len(diffs),
        wonBoth=flips[True, True],
        gained=flips[False, True],
        lost=flips[True, False],
        neither=flips[False, False],
        cityDelta=delta,
        lower=lower if confirm else None,
        passed=historical_pass if historical else not flags,
    )


def passenger_crossings(rows, control, candidate):
    """Compare corresponding first crossings and keep early endings in the denominator."""
    left, right = ({(r["nation"], r["seed"]): r.get("crossing") for r in rows if r["arm"] == a}
                   for a in (control, candidate))

    def opening(record):
        return {key: value for key, value in record.items() if key != "landed"}

    def complete(record):
        return "landed" in record and record["landed"] - record["turn"] <= record["window"]

    matched = [(a, right[key]) for key, a in left.items()
               if a and right[key] and opening(a) == opening(right[key])]
    outcomes = Counter((complete(a), complete(b)) for a, b in matched)
    return dict(controlOpportunity=sum(bool(r) for r in left.values()),
                candidateOpportunity=sum(bool(r) for r in right.values()),
                matched=len(matched), controlLanded=outcomes[True, True] + outcomes[True, False],
                candidateLanded=outcomes[True, True] + outcomes[False, True],
                gained=outcomes[False, True], lost=outcomes[True, False])


def report(root, cells, stamp):
    rows = []
    battles = []
    expected = {f"{n}-{s}-{a}" for n, s, a in cells}
    if {p.parent.name for p in root.glob("*/result.json")} != expected:
        raise ValueError("Incomplete or extra cells")
    for n, s, a in cells:
        p = root / f"{n}-{s}-{a}"
        r = json.loads((p / "result.json").read_text())
        if (r["nation"], r["seed"], r["arm"], r["stamp"]) != (n, s, a, stamp):
            raise ValueError(p)
        if (r["winner"] == n) != (r["verifiedSteps"] > 0):
            raise ValueError("Unverified winner")
        rows.append(r)
        battles.extend(
            [[n, s, a, *b] for b in json.loads((p / "defences.json").read_text())]
        )
    if len({r["source"] for r in rows}) != 1:
        raise ValueError("Mixed engine sources")
    confirm = stamp["phase"] in ("confirm", "fixed")
    historical = stamp.get("plan") == FRONTIER_PLAN
    control, candidate = stamp.get("control", "local"), stamp.get("candidate", "guard")
    verdict = pair(rows, control, candidate, confirm, historical=historical)
    if not historical:
        verdict.update(control=control, candidate=candidate)
        if not confirm or len({r["arm"] for r in rows}) > 2:
            verdict["comparisons"] = {
                a: pair(rows, control, a)
                for a in sorted({r["arm"] for r in rows} - {control})
            }
    if any(r.get("policy", {}).get("observePassengerFleet", False) for r in rows):
        verdict["crossings"] = {
            a: passenger_crossings(rows, control, a)
            for a in sorted({r["arm"] for r in rows} - {control})
        }
    out = root / "tables"
    out.mkdir(exist_ok=True)
    (out / "results.jsonl").write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows)
    )
    (out / "decision.json").write_text(json.dumps(verdict, indent=2) + "\n")
    with (out / "defences.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            "nation seed arm turn army foe attack destroyed menLost ownTile danger action priorFoeTile distance relation defenceWin".split()
        )
        w.writerows(battles)
    arms = list(dict.fromkeys(r["arm"] for r in rows))
    lines = [
        ("# Frontier " if historical else "# Campaign ") + stamp["phase"],
        "",
        f"Game {stamp['engine']} · {len(rows)} campaigns · {sum(r['verifiedSteps']>0 for r in rows)} wins verified over {sum(r['verifiedSteps'] for r in rows):,} replay steps.",
        "",
        "| Nation | Arm | Wins | Near | Lost | Mean cities | Caught | Lost attacking | Deserted | Field casualties |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for nation in ["All", *dict.fromkeys(r["nation"] for r in rows)]:
        for a in arms:
            x = stats(
                [
                    r
                    for r in rows
                    if r["arm"] == a and (nation == "All" or r["nation"] == nation)
                ]
            )
            lines.append(
                "| "
                + " | ".join(
                    [
                        nation,
                        a,
                        *[f"{v:,.2f}" if i == 3 else f"{v:,}" for i, v in enumerate(x)],
                    ]
                )
                + " |"
            )
    lines.extend(
        [
            "",
            f"## {candidate.capitalize()} against {control}",
            "",
            f"{verdict['pairs']} pairs, {verdict['wonBoth']} wins in both, {verdict['gained']} gained, {verdict['lost']} given up and {verdict['neither']} wins in neither. Mean city difference {verdict['cityDelta']:+.2f}. Gate {'passed' if verdict['passed'] else 'failed'}.",
        ]
    )
    if "crossings" in verdict:
        lines.extend([
            "",
            "## First qualifying ferry crossing",
            "",
            "| Arm | Control opportunities | Candidate opportunities | Matched opportunities | Landings within 24 turns, control / candidate | Landings gained / lost |",
            "|---|---:|---:|---:|---:|---:|",
        ])
        for name, x in verdict["crossings"].items():
            lines.append(f"| {name} | {x['controlOpportunity']} | {x['candidateOpportunity']} | {x['matched']} "
                         f"| {x['controlLanded']} / {x['candidateLanded']} | {x['gained']} / {x['lost']} |")
        lines.extend(["", "Match the complete recorded pre-order snapshot. A matching opportunity whose passenger "
                      "does not land on the forecast shore by the deadline counts as unfinished. Unmatched first "
                      "opportunities stay in the campaign comparison. See the campaign records for individual timings."])
    if len(arms) == 8 and all("cities100" in r["metrics"] for r in rows):
        from guard_effects import SWITCHES, tables
        if len({tuple(r["policy"][key] for key in SWITCHES) for r in rows}) == 8:
            lines.extend(tables(rows, arms))
    if not historical:
        if verdict["review"]:
            lines.append("Review needed for " + ", ".join(verdict["review"]) + ".")
        else:
            lines.append(
                "No observed aggregate regression. Review behaviour evidence and nation results before recommending adoption."
            )
    if confirm and verdict["lower"] is not None:
        lines.append(f"Lower bound {verdict['lower']:.2f} cities.")
    if any(r.get("policy", {}).get("observeRecruitment") for r in rows):
        lines.extend([
            "",
            "## Standing recruitment and army composition",
            "",
            "| Arm | Heavy trained | Archers trained | Light trained | Light hired | Mean training spend | Heavy / archer slots | Heavy / archer troops | Cities at 100 / 200 |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ])
        for arm in arms:
            games = [row for row in rows if row["arm"] == arm]
            totals = Counter()
            for row in games:
                totals.update(row["metrics"])
            shares = []
            for unit in ("Slots", "Troops"):
                denominator = totals["roster" + unit]
                shares.append(" / ".join(
                    f"{totals[f'roster{kind}{unit}'] / denominator:.1%}"
                    for kind in ("Heavy", "Archer")
                ) if denominator else "—")
            trained = [totals[key] for key in (
                "trained-heavy_infantry", "trained-archers", "trained-light_infantry", "hired-light_infantry",
            )]
            pace = " / ".join(f"{totals[f'cities{turn}'] / len(games):.1f}" for turn in (100, 200))
            lines.append("| " + " | ".join([
                arm, *[f"{count:,}" for count in trained], f"{totals['trainingSpend'] / len(games):,.0f}",
                *shares, pace,
            ]) + " |")
        lines.extend([
            "",
            "Roster shares use end-of-turn observations of armies with eight or more units. City means carry terminal counts forward for campaigns that finished early.",
        ])
    lines.extend(
        [
            "",
            "## First incoming attack since the last own turn",
            "",
            "| Arm | Prior forecast | Defences | Expected survival | Observed survival |",
            "|---|---|---:|---:|---:|",
        ]
    )
    for a in arms:
        for lo, hi in [(0, 0.55), (0.55, 0.8), (0.8, 1.01)]:
            subset = [
                b
                for b in battles
                if b[2] == a and b[6] == 1 and b[-1] != "" and lo <= float(b[-1]) < hi
            ]
            if subset:
                lines.append(
                    f"| {a} | {lo:.0%} to {min(1,hi):.0%} | {len(subset)} | {st.mean(float(b[-1]) for b in subset):.1%} | {st.mean(b[7]=='False' for b in subset):.1%} |"
                )
    lines.extend(
        [
            "",
            "Prior estimates cover visible enemies within 32 tiles. Missing estimates and later attacks are excluded from this table and retained in the CSV. Near means 300–333 cities at expiry. Lost counts lost seats. All games count toward the city mean.",
            "",
            "[Campaign records](results.jsonl) · [All defences](defences.csv) · [Decision](decision.json)",
        ]
    )
    (out / "README.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return verdict
