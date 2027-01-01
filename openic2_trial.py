"""Large paired trials of OpenIC2. Runs any pinned revisions and options, many games each. See OPENIC2-TRIALS.md."""

import argparse, concurrent.futures, csv, functools, json, math, os, re, statistics, subprocess, tarfile, tempfile
from pathlib import Path
from lab import digest

REPOSITORY = "https://github.com/diegoami/OpenIC2"
COLUMNS = "nation seed arm outcome lostBy turn cities destroyed destroyedMen battles battlesWon replayedTurns".split()
FIXED = "--sight player --battles map --general focus3 --others formula --turns 480".split()
OWN = {"--nations", "--seeds", "--trace", "--verify", "--verify-all", *FIXED[::2]}
LOST = {"not been paid": "unpaid", "unpopularity": "unpopular", "conquer": "conquered"}


def load(path):
    spec = json.loads(Path(path).read_text())
    arms, nations, (first, last) = spec["arms"], spec["nations"], spec["seeds"]
    names = [*arms, *nations]
    if len(arms) < 2 or not all(re.fullmatch("[a-z0-9][a-z0-9.-]{0,40}", n) for n in names):
        raise ValueError("Name at least two arms, and the nations")
    if len(set(nations)) != len(nations) or not 0 < first <= last < 2**31:
        raise ValueError("Need unique nations and a range of positive seeds")
    if spec["control"] not in arms or spec["candidate"] not in arms or spec["control"] == spec["candidate"]:
        raise ValueError("Choose distinct control and candidate arms")
    for text in ("question", "behaviour", "prediction", "counterexample"):
        if not spec[text]:
            raise ValueError(f"Write down the {text} before play")
    for arm in arms.values():
        if not re.fullmatch("[a-f0-9]{40}", arm["engine"]):
            raise ValueError("Pin a full OpenIC2 SHA for each arm")
    if "sourcePatch" in spec:
        patch = spec["sourcePatch"]
        if not re.fullmatch(r"experiments/openic2/[a-z0-9/-]+\.patch", patch["file"]):
            raise ValueError("Keep the reviewed source patch under experiments/openic2")
        if digest(Path(patch["file"])) != patch["sha256"]:
            raise ValueError("The OpenIC2 source patch differs from the frozen plan")
    for options in [arm.get("options", []) for arm in arms.values()] + list(spec.get("nationOptions", {}).values()):
        if OWN & set(options) or not all(type(o) is str for o in options):
            raise ValueError("The runner sets " + " ".join(sorted(OWN)))
    return spec


def cells(spec):
    first, last = spec["seeds"]
    return [(n, s, a) for s in range(first, last + 1) for n in spec["nations"] for a in spec["arms"]]


def parse(cell, text, trace, replay=True):
    """One finished game. A game that stops before its end keeps its own outcome, and blocks its arm."""
    nation, seed, arm = cell
    hit = re.search(rf"^{nation} {seed} focus3 (WON|time|lost|stuck|stopped) turn (\d+) cities (\d+) .*? battles (\d+)/(\d+) faults \d+ .*? \| ?(.*)$", text, re.M)
    if not hit:
        raise ValueError(f"{cell}: {text[:300]}")
    outcome, turn, cities, won, battles, end = hit.groups()
    again = re.search(r"played again from the record: the same in all (\d+) turns", text)
    if outcome == "WON" and replay and not again:
        raise ValueError(f"{cell}: the win did not replay")
    gone = [int(men) for men in re.findall(r"^  lost: \S+ (\d+) to 0 men", trace, re.M)]
    why = next((short for words, short in LOST.items() if words in end), "other") if outcome == "lost" else ""
    values = nation, seed, arm, outcome, why, int(turn), int(cities), len(gone), sum(gone), int(battles), int(won), int(again[1]) if again else 0
    return dict(zip(COLUMNS, values))


def build_folder(revision, patch):
    return Path("work/openic2") / (f"{revision}-{patch['sha256']}" if patch else revision)


def build(checkout, revision, patch=None):
    """From the named commit, never from the working tree."""
    out = build_folder(revision, patch)
    if (out / "OpenIC2.Trial.dll").exists():
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        tar = Path(tmp).resolve() / "source.tar"
        subprocess.run(["git", "-C", str(checkout), "archive", revision, "-o", str(tar)], check=True)
        with tarfile.open(tar) as f:
            f.extractall(Path(tmp) / "source", filter="data")
        if patch:
            subprocess.run(["git", "apply", "--no-index", str(Path(patch["file"]).resolve())],
                           cwd=Path(tmp) / "source", check=True)
        env = dict(os.environ, DOTNET_CLI_TELEMETRY_OPTOUT="1", AVALONIA_TELEMETRY_OPTOUT="1")
        subprocess.run(["dotnet", "build", "src/OpenIC2.Trial", "-c", "Release", "-v", "q", "--nologo", "-o", str(Path(tmp).resolve() / "bin")],
                       cwd=Path(tmp) / "source", env=env, check=True)
        (Path(tmp) / "bin").rename(out)


def play(cell, spec, root, data):
    nation, seed, arm = cell
    folder = root / arm
    folder.mkdir(parents=True, exist_ok=True)
    done = folder / f"{nation}-{seed}.txt"
    if done.exists():
        return
    part, trace = done.with_suffix(".part"), done.with_suffix(".trace")
    chosen = spec["arms"][arm]
    executable = build_folder(chosen["engine"], spec.get("sourcePatch")) / "OpenIC2.Trial.dll"
    command = ["dotnet", str(executable), str(data), "--nations", nation, "--seeds", str(seed), *FIXED,
               *spec.get("options", []), *spec.get("nationOptions", {}).get(nation, []), *chosen.get("options", []), "--trace", str(trace), "--verify"]
    env = dict(os.environ, DOTNET_gcConcurrent="0", DOTNET_GCgen0size="0x4000000", DOTNET_TieredPGO="0")
    result = subprocess.run(command, capture_output=True, text=True, timeout=900, env=env)
    if result.returncode:
        raise RuntimeError(f"{cell}: {result.stderr[-1200:]}")
    parse(cell, result.stdout, trace.read_text())
    part.write_text(result.stdout)
    part.rename(done)


def collect(spec, root):
    rows = []
    for cell in cells(spec):
        done = root / cell[2] / f"{cell[0]}-{cell[1]}.txt"
        rows.append(parse(cell, done.read_text(), done.with_suffix(".trace").read_text(), spec.get("replay", True)))
    return rows


def sign(a, b):
    """Two-sided sign test."""
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(max(a, b), n + 1)) / 2**n) if n else 1.0


def quantile(degrees, level=0.99):
    """Two-sided quantile of Student's t."""
    def inside(t, steps=2000):
        f = lambda x: (1 + x * x / degrees) ** (-(degrees + 1) / 2)
        h = t / steps
        area = h / 3 * (f(0) + f(t) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, steps)))
        return 2 * area * math.exp(math.lgamma((degrees + 1) / 2) - math.lgamma(degrees / 2)) / math.sqrt(degrees * math.pi)
    low, high = 0.0, 100.0
    for _ in range(50):
        middle = (low + high) / 2
        low, high = (middle, high) if inside(middle) < level else (low, middle)
    return low


def interval(differences):
    """Mean with its 99% interval. One value for each seed, because games with one seed are not independent."""
    mean = statistics.mean(differences)
    half = quantile(len(differences) - 1) * statistics.stdev(differences) / math.sqrt(len(differences)) if len(differences) > 1 else math.inf
    return mean, mean - half, mean + half


def rate(rows):
    return 100 * sum(r["destroyed"] for r in rows) / sum(r["turn"] for r in rows)


def compare(rows, control, arm):
    of = {(r["arm"], r["nation"], r["seed"]): r for r in rows}
    seeds, nations = sorted({r["seed"] for r in rows}), sorted({r["nation"] for r in rows})
    old = {k[1:]: r for k, r in of.items() if k[0] == control}
    new = {k[1:]: r for k, r in of.items() if k[0] == arm}
    if old.keys() != new.keys():
        raise ValueError("Incomplete grid")
    count = lambda side, outcome: sum(r["outcome"] == outcome for r in side.values())
    only = lambda a, b, outcome: sum(a[k]["outcome"] == outcome != b[k]["outcome"] for k in a)
    mean = lambda side: statistics.mean(r["cities"] for r in side.values())
    halted = count(new, "stuck") + count(new, "stopped") + count(old, "stuck") + count(old, "stopped")
    held = count(new, "WON") >= count(old, "WON") and count(new, "lost") <= count(old, "lost") and mean(new) >= mean(old)
    result = dict(arm=arm, held=held, halted=halted, verdict="blocked" if halted else "held" if held else "review",
                  cities=interval([statistics.mean(new[n, s]["cities"] - old[n, s]["cities"] for n in nations) for s in seeds]),
                  destroyed=interval([rate([new[n, s] for n in nations]) - rate([old[n, s] for n in nations]) for s in seeds]))
    for outcome in ("WON", "lost"):
        a, b = only(new, old, outcome), only(old, new, outcome)
        result[outcome] = a, b, sign(a, b)
    return result


def report(spec, name, plan, rows, dest):
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / "results.tsv").open("w", newline="") as f:
        w = csv.DictWriter(f, COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    control = spec["control"]
    by = lambda arm, nation=None: [r for r in rows if r["arm"] == arm and nation in (None, r["nation"])]
    count = lambda rr, outcome: sum(r["outcome"] == outcome for r in rr)
    cities = lambda rr: statistics.mean(r["cities"] for r in rr)
    others = [a for a in spec["arms"] if a != control]
    results = {a: compare(rows, control, a) for a in others}
    span = lambda v, digits: "{:+.{d}f} ({:+.{d}f} to {:+.{d}f})".format(*v, d=digits)
    lines = [f"# OpenIC2 · {name}", "", spec["question"], "", f"[Plan](../../../experiments/openic2/{name}.json) `{plan[:12]}` · [every game](results.tsv) · {len(rows)} games. "
             "Computed by `openic2_trial.py report`; do not edit.", ""]
    if spec.get("note"):
        lines += [spec["note"], ""]
    if patch := spec.get("sourcePatch"):
        lines += [f"[Trial patch](../../../{patch['file']}) `{patch['sha256'][:12]}`.", ""]
    lines += ["| Arm | OpenIC2 | Wins | Near | Lost seats | Unpaid | Unpopular | Conquered | Mean cities | Armies gone in 100 turns |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for a, arm in spec["arms"].items():
        rr = by(a)
        why = " | ".join(str(sum(r["lostBy"] == w for r in rr)) for w in LOST.values())
        near = sum(r["outcome"] == "time" and 300 <= r["cities"] <= 333 for r in rr)
        lines.append(f"| {a} | [{arm['engine'][:7]}]({REPOSITORY}/tree/{arm['engine']}) | {count(rr, 'WON')} | {near} | {count(rr, 'lost')} | {why} | {cities(rr):.1f} | {rate(rr):.2f} |")
    lines += ["", f"Against {control}, with the same nations and seeds:", "", "| Arm | Won only by it / only by the control | Lost only by it / only by the control | Cities (99%) | Armies gone in 100 turns (99%) | Campaign check |",
              "|---|---|---|---|---|---|"]
    for a, r in results.items():
        pair = lambda v: "{} / {}, p = {:.2g}".format(*v)
        lines.append(f"| {a} | {pair(r['WON'])} | {pair(r['lost'])} | {span(r['cities'], 1)} | {span(r['destroyed'], 2)} | {r['verdict']}{' (' + str(r['halted']) + ' unfinished)' if r['halted'] else ''} |")
    lines += ["", "`held` means at least as many wins, no more lost seats and at least as many cities, as [the rules](../../../RULES.md) ask. It does not show a stronger player. "
              "`review` means one of the three is worse. An unfinished game blocks.", "", "Wins / lost seats / mean cities by nation:", "",
              "| Nation | " + " | ".join(spec["arms"]) + " |", "|---|" + "---|" * len(spec["arms"])]
    for n in spec["nations"]:
        lines.append(f"| {n} | " + " | ".join(f"{count(by(a, n), 'WON')} / {count(by(a, n), 'lost')} / {cities(by(a, n)):.0f}" for a in spec["arms"]) + " |")
    (dest / "README.md").write_text("\n".join(lines) + "\n")
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["plan", "build", "run", "report"])
    p.add_argument("experiment", type=Path)
    p.add_argument("--checkout", type=Path, default=Path("../OpenIC2"), help="for build: a clone that contains the pinned commits")
    p.add_argument("--output", type=Path)
    p.add_argument("--results", type=Path, help="for report: where the tables go")
    p.add_argument("--jobs", type=int, default=4)
    args = p.parse_args()
    spec, name, plan = load(args.experiment), args.experiment.stem, digest(args.experiment)
    root = args.output or Path("work/openic2-runs") / name
    if args.action == "plan":
        print(f"{name} {plan}: {len(cells(spec))} games")
    elif args.action == "build":
        for revision in {arm["engine"] for arm in spec["arms"].values()}:
            build(args.checkout, revision, spec.get("sourcePatch"))
    else:
        root.mkdir(parents=True, exist_ok=True)
        stamp = root / "plan"
        if not stamp.exists():
            stamp.write_text(plan)
        if stamp.read_text() != plan:
            raise ValueError("The plan has changed since these games began")
        if args.action == "run":
            data = Path(os.environ["OPENIC2_DATA"]).resolve(strict=True)
            with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
                list(pool.map(functools.partial(play, spec=spec, root=root, data=data), cells(spec)))
        else:
            for arm, result in report(spec, name, plan, collect(spec, root), args.results or root / "tables").items():
                print(arm, json.dumps(result))


if __name__ == "__main__":
    main()
