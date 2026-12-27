"""Read-only adapter for OpenIC2.Trial. The owner's game data stays local."""

import argparse, json, os, re, subprocess
from pathlib import Path
from lab import load, digest

REV = "bf327c51c5cab600c2db681e3519f5661d7da2f3"
ARMS = ("baseline", "purse")


def parse(text, n, s, arm):
    hit = re.search(
        rf"^{n} {s} focus3 (WON|time|lost) turn (\d+) cities (\d+) peak \d+ every .*? battles (\d+)/(\d+) faults (\d+)",
        text,
        re.M,
    )
    if not hit:
        raise ValueError("Trial did not finish normally: " + text[:300])
    status, t, c, w, b, f = hit.groups()
    verification = re.search(
        r"played again from the record: the same in all (\d+) turns", text
    )
    if status == "WON" and not verification:
        raise ValueError("Unverified OpenIC2 win")
    return dict(
        nation=n,
        seed=s,
        arm=arm,
        engine=REV,
        fixes="all",
        sight="player",
        general="focus3",
        others="formula",
        round=int(t),
        cities=int(c),
        winner=n if status == "WON" else None,
        outcome=status,
        verifiedTurns=int(verification[1]) if verification else 0,
        battles=int(b),
        battlesWon=int(w),
        faults=int(f),
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--experiment", type=Path, default=Path("experiments/frontier.json"))
    p.add_argument("--output", type=Path, default=Path("work/open-pilot"))
    args = p.parse_args()
    spec = load(args.experiment)
    if (
        spec["computer"] != "formula"
        or spec["repeat"] != "on"
        or spec["scenario"] != "classical-mediterranean"
    ):
        raise ValueError("Unsupported OpenIC2 rules")
    arms = spec.get("openic2", ARMS)
    data = Path(os.environ["OPENIC2_DATA"]).resolve(strict=True)
    if Path("work/open/revision").read_text().strip() != REV:
        raise ValueError("Wrong OpenIC2 commit")
    args.output.mkdir(exist_ok=True, parents=True)
    rows = []
    for n, seeds in spec["seeds"].items():
        s = seeds[0]
        for a in arms:
            path = args.output / f"{n}-{s}-{a}.json"
            if not path.exists():
                cmd = [
                    "dotnet",
                    "work/open/bin/OpenIC2.Trial.dll",
                    str(data),
                    "--nations",
                    n,
                    "--seeds",
                    str(s),
                    "--sight",
                    "player",
                    "--battles",
                    "map",
                    "--general",
                    "focus3",
                    "--planning",
                    "standard",
                    "--others",
                    "formula",
                    "--fixes",
                    "all",
                    "--turns",
                    "480",
                    "--arm",
                    a,
                    "--verify",
                ]
                text = subprocess.run(
                    cmd, capture_output=True, check=True, text=True, timeout=900
                ).stdout
                r = parse(text, n, s, a)
                r["plan"] = digest(args.experiment)
                with path.open("x") as out:
                    json.dump(r, out)
            r = json.loads(path.read_text())
            if (r["nation"], r["seed"], r["arm"], r["engine"], r["plan"]) != (
                n,
                s,
                a,
                REV,
                digest(args.experiment),
            ):
                raise ValueError(path)
            print(n, s, a, r["outcome"], r["cities"], r["verifiedTurns"], flush=True)
            rows.append(r)
    dest = args.output / "tables"
    dest.mkdir(exist_ok=True)
    (dest / "results.jsonl").write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows)
    )
    lines = [
        "# OpenIC2 · shared pilot seeds",
        "",
        f"Pinned [OpenIC2](https://github.com/diegoami/OpenIC2/tree/{REV}) with all fixes. Each cell gives outcome and cities. Purse funds mercenaries at town visits. These are native OpenIC2 arms.",
        "",
        f"| Nation | Seed | {arms[0].capitalize()} | {arms[1].capitalize()} |",
        "|---|---:|---|---|",
    ]
    for x, y in zip(rows[::2], rows[1::2]):
        lines.append(
            f"| {x['nation']} | {x['seed']} | {x['outcome']} {x['cities']} | {y['outcome']} {y['cities']} |"
        )
    lines += [
        "",
        "| Arm | Wins | Near | Lost | Mean cities | Verified wins |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for a in arms:
        rr = [r for r in rows if r["arm"] == a]
        lines.append(
            f"| {a} | {sum(r['outcome']=='WON' for r in rr)} | {sum(r['outcome']=='time' and 300<=r['cities']<=333 for r in rr)} | {sum(r['outcome']=='lost' for r in rr)} | {sum(r['cities'] for r in rr)/len(rr):.2f} | {sum(r['verifiedTurns']>0 for r in rr)} |"
        )
    (dest / "README.md").write_text(
        "\n".join(lines) + "\n\n[Trial results](results.jsonl)\n"
    )


if __name__ == "__main__":
    main()
