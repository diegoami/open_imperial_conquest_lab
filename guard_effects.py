"""Contrasts of complete Guard switch grids. A nation-seed supplies one observation."""

from collections import defaultdict
from itertools import combinations
from statistics import mean, stdev
from math import sqrt

SWITCHES = ("protectRecruiters", "protectFerries", "siegeProjection")


def measures(row):
    m = row["metrics"]
    return (
        m.get("caught", 0) + m.get("lostAttacking", 0),
        m["cities100"],
        m["cities200"],
        row["cities"],
        int(row["winner"] == row["nation"]),
        int(row["ending"].startswith("The Strategist lost control")),
    )


def effects(rows):
    groups = defaultdict(dict)
    for r in rows:
        mask = tuple(1 if r["policy"][k] else -1 for k in SWITCHES)
        group = groups[r["nation"], r["seed"]]
        if mask in group:
            raise ValueError("Duplicate Guard configuration")
        group[mask] = measures(r)
    if not groups or any(len(group) != 8 for group in groups.values()):
        raise ValueError("Missing Guard configuration")
    for size in (1, 2, 3):
        for indices in combinations(range(3), size):
            diffs = []
            for group in groups.values():
                positive, negative = [], []
                for mask, values in group.items():
                    (
                        positive
                        if sum(mask[i] < 0 for i in indices) % 2 == 0
                        else negative
                    ).append(values)
                diffs.append(
                    [mean(a) - mean(b) for a, b in zip(zip(*positive), zip(*negative))]
                )
            yield " × ".join(SWITCHES[i] for i in indices), [
                (mean(x), stdev(x) / sqrt(len(x))) for x in zip(*diffs)
            ]


def tables(rows, arms):
    lines = [
        "",
        "## Army preservation and expansion",
        "",
        "Loss rate is total field armies destroyed on either initiative per 100 campaign rounds. Early finishes retain their last city count. Defections include cascades. Mission counts are logged interventions, including refused attempts.",
        "",
        "| Arm | Destroyed | Per 100 rounds | Cities 100 | Cities 200 | Unpaid | Unpopular | Conquered | Stormed | Defected | Cascade | Recruiter | Ferry | Siege veto |",
        "|---|" + "---:|" * 13,
    ]
    for arm in arms:
        subset = [r for r in rows if r["arm"] == arm]
        lost = sum(measures(r)[0] for r in subset)
        turns = sum(r["round"] for r in subset)

        def total(prefix):
            return sum(
                v
                for r in subset
                for k, v in r["metrics"].items()
                if k.startswith(prefix)
            )

        values = [
            arm,
            lost,
            f"{100*lost/turns:.3f}" if turns else "n/a",
            *(
                f"{mean(r['metrics'][k] for r in subset):.2f}"
                for k in ("cities100", "cities200")
            ),
            *(
                total(k)
                for k in (
                    "fall-Unpaid",
                    "fall-Unpopularity",
                    "fall-Conquered",
                    "storm",
                    "defection",
                    "cascade",
                    "hire-",
                    "ferry-",
                    "siege-veto",
                )
            ),
        ]
        lines.append("| " + " | ".join(map(str, values)) + " |")
    lines.extend(
        [
            "",
            "## Guard effects",
            "",
            "Mean difference ± one standard error across nation-seeds. Main effects average on minus off over the other switches. Interactions compare positive and negative products of the switch signs. Win and seat loss differences are percentage points.",
            "",
            "| Contrast | Destroyed | Cities 100 | Cities 200 | Final cities | Wins | Seats lost |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for label, stats in effects(rows):
        formatted = []
        for i, (delta, se) in enumerate(stats):
            scale = 100 if i >= 4 else 1
            formatted.append(f"{delta*scale:+.2f} ± {se*scale:.2f}")
        lines.append("| " + " | ".join([label, *formatted]) + " |")
    return lines
