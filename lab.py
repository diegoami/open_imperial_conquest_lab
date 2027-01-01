"""Reproducible paired campaigns. Standard library only."""

import argparse, concurrent.futures, hashlib, json, os, re, subprocess, tempfile
from pathlib import Path
from collections import Counter
from profiles import profiles

game = Path("work/game").resolve()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique_keys(pairs):
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return values


def load(file):
    spec = json.loads(file.read_text(), object_pairs_hook=unique_keys)
    fields = set(
        "engine scenario information general computer repeat control arms prediction gate seeds candidate profiles openic2 evidence counterexample fixed nativePressure dataTree campaignTrials".split()
    )
    if set(spec) - fields:
        raise ValueError(f"Unknown settings: {sorted(set(spec)-fields)}")
    if "profiles" in spec and "candidate" not in spec:
        raise ValueError("Name the candidate for confirmation")
    if not re.fullmatch("[a-f0-9]{40}", spec["engine"]):
        raise ValueError("Pin a full game SHA")
    if not spec["seeds"] or not all(re.fullmatch("[a-z]+", n) for n in spec["seeds"]):
        raise ValueError("Bad nations")
    seeds = sum(spec["seeds"].values(), [])
    if (
        len(set(map(len, spec["seeds"].values()))) != 1
        or not seeds
        or len(set(seeds)) != len(seeds)
        or not all(type(s) == int and 0 < s < 2**31 for s in seeds)
    ):
        raise ValueError("Need balanced, unique positive seeds")
    if spec["scenario"] != "classical-mediterranean":
        raise ValueError("Unsupported scenario")
    if "campaignTrials" in spec:
        from campaign_trials import validate
        validate(spec)
    elif "nativePressure" in spec or "dataTree" in spec:
        if (spec.get("nativePressure") is not True or not re.fullmatch("[a-f0-9]{40}", spec.get("dataTree", ""))
                or spec["computer"] != "map" or spec["repeat"] != "off"
                or spec["arms"] not in (["live", "pressure"], ["live", "pressure", "defence"])
                or spec["control"] != "live" or spec.get("candidate") != spec["arms"][-1]
                or spec.get("profiles") != {arm: {} for arm in spec["arms"]}):
            raise ValueError("Unexpected native pressure comparison")
    profiles(spec)
    if (
        spec["information"] != "player"
        or spec["general"] != "focus-v3"
        or spec["computer"] not in ("map", "formula")
        or spec["repeat"] not in ("on", "off")
    ):
        raise ValueError("Invalid profile")
    return spec


def first_phase(spec):
    return "fixed" if spec.get("fixed") else "pilot"


def plan(spec, phase):
    """A fixed trial plays every listed arm on every seed. No small pilot decides whether it goes on."""
    if bool(spec.get("fixed")) != (phase == "fixed"):
        raise ValueError("Use --phase fixed for plans that say fixed, and only for those")
    for n, seeds in spec["seeds"].items():
        for s in ({"pilot": seeds[:1], "confirm": seeds[1:], "fixed": seeds}[phase]):
            for a in (
                spec["arms"]
                if phase in ("pilot", "fixed")
                else [spec["control"], spec.get("candidate", "guard")]
            ):
                yield n, s, a


def partition(cells, index, count):
    if not 0 <= index < count <= len(cells):
        raise ValueError("Invalid or empty shard")
    return cells[index::count]


def collect(log, crossing_events=None):
    ends = {}
    attacks = Counter()
    fights = []
    metrics = Counter()
    council_state = None
    fleet_orders = {}
    for line in log.read_text().splitlines():
        k, t, u, *v = line.split(",")
        if k == "end":
            ends[u] = v
            attacks[u] = 0
        elif k == "fall":
            metrics["fall-" + u] += 1
        elif k == "town":
            metrics[u] += 1
        elif k == "training":
            troops, cost, *quarterly_pay = map(int, v)
            metrics["trained-" + u] += 1
            metrics[f"trainedSize-{u}-{troops}"] += 1
            metrics["trainedTroops"] += troops
            metrics["trainingSpend"] += cost
            if quarterly_pay:
                metrics["trainingQuarterlyPay"] += quarterly_pay[0]
        elif k == "hiring":
            metrics["hired-" + u] += 1
        elif k == "mobilized":
            metrics["mobilizedTroops"] += int(v[0])
        elif k == "field-recruit":
            _target, gain = v
            metrics["fieldRecruitForecasts"] += 1
            metrics["fieldRecruitWinGainBp"] += int(gain)
        elif k == "council-state":
            metrics["councilTurns"] += 1
            council_state = dict(zip(("turn", "towns", "cash", "unity"), map(int, (t, u, *v[:2])), strict=True))
        elif k == "council":
            action, benefit, cost = v
            metrics[f"council-{u}-{action}"] += 1
            if action == "eligible" and council_state is not None:
                for name, value in council_state.items():
                    metrics.setdefault(f"council-first-{u}-{name}", value)
            if action == "selected":
                metrics[f"council-{u}-selectedBenefitMilliCities"] += round(float(benefit) * 1000)
                metrics[f"council-{u}-selectedCostMilliCities"] += round(float(cost) * 1000)
        elif k == "crossing" and crossing_events is not None:
            crossing_events.append((t, u, *v))
        elif k == "fleet-study":
            milestone = v[0]
            metrics[f"fleet-study-{milestone}"] += 1
            if milestone == "ordered":
                fleet_orders[u] = int(t)
            elif u in fleet_orders and milestone in ("completed", "first-eligible-passenger", "ready-at-port", "first-boarding"):
                metrics[f"fleet-study-order-to-{milestone}-rounds"] += int(t) - fleet_orders[u]
        elif k == "pay":
            disposition, amount = v
            metrics[f"earlyPay-{disposition}"] += 1
            metrics[f"earlyPayTalents-{disposition}"] += int(amount)
        elif k == "roster":
            for name, value in zip(
                ("rosterSlots", "rosterHeavySlots", "rosterArcherSlots", "rosterTroops", "rosterHeavyTroops", "rosterArcherTroops"),
                v,
                strict=True,
            ):
                metrics[name] += int(value)
            metrics["rosterObservations"] += 1
        elif k == "decision":
            metrics["-".join(v)] += 1
        elif k == "desert":
            metrics["deserters"] += int(v[0])
        elif k == "outside":
            metrics["remoteRequests"] += 1
        elif k == "field":
            foe, initiative, loss, dead = v
            metrics["battles"] += 1
            metrics["fieldMen"] += int(loss)
            if initiative == "True":
                metrics["lostAttacking"] += int(dead == "True")
                continue
            attacks[u] += 1
            tile, danger, action, prior = ends.get(u, ("", "", "", ""))
            match = next(
                (x.split(":")[1:] for x in prior.split("|") if x.startswith(foe + ":")),
                [""] * 4,
            )
            fights.append(
                [t, u, foe, attacks[u], dead, loss, tile, danger, action, *match]
            )
            metrics["caught"] += int(dead == "True")
        else:
            raise ValueError(line)
    return dict(metrics), fights


def run(cell, spec, root, stamp):
    n, s, a = cell
    policy = profiles(spec)[a]
    dest = root / f"{n}-{s}-{a}"
    if (dest / "result.json").exists():
        if json.loads((dest / "result.json").read_text())["stamp"] != stamp:
            raise ValueError("Incompatible resume")
        return
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        p = Path(tmp).resolve()

        if spec.get("campaignTrials"):
            from campaign_trials import play
            return play(game, cell, spec, p, dest, stamp)
        if spec.get("nativePressure"):
            from pressure import play
            return play(game, cell, p, dest, stamp)

        def invoke(name, verify):
            out = p / (name + ".jsonl")
            cmd = [
                "dotnet",
                "rendered/lab/IC2.Experiments.dll",
                "observe-strategist",
                "--scenario",
                spec["scenario"],
                "--seat",
                n,
                "--seed",
                str(s),
                "--information",
                spec["information"],
                "--battles",
                spec["general"],
                "--computer-battles",
                spec["computer"],
                "--repeat-turn",
                spec["repeat"],
                "--out",
                str(out),
            ]
            if verify:
                cmd += ["--verify-orders", str(p / "win.orders")]
            with (p / (name + ".log")).open("w") as err:
                rc = subprocess.run(
                    cmd,
                    cwd=game,
                    env=dict(
                        os.environ,
                        LAB_NATION=n,
                        LAB_POLICY=json.dumps(policy, sort_keys=True),
                    ),
                    stderr=err,
                    stdout=subprocess.PIPE,
                    text=True,
                    timeout=900,
                )
            if rc.returncode:
                raise RuntimeError(
                    cell, rc.stdout[-400:], (p / (name + ".log")).read_text()[-1200:]
                )
            lines = out.read_text().splitlines()
            return json.loads(lines[0]), json.loads(lines[-1])

        h, v = invoke("primary", False)
        if json.loads(h["labPolicy"]) != policy:
            raise ValueError("Incorrect policy receipt")
        if h["scenario"] != spec["scenario"] or h["mapPeace"] != "auto":
            raise ValueError(h)
        if (
            h["nation"],
            h["seed"],
            h["strategist"],
            h["information"],
            h["battleInformation"],
            h["computerBattles"],
            h["repeatTurn"],
            h["battles"],
        ) != (
            n,
            s,
            "3",
            "player",
            "player",
            spec["computer"],
            spec["repeat"] == "on",
            spec["general"],
        ):
            raise ValueError(h)
        events = []
        m, b = collect(p / "primary.log", events)
        from crossings import episodes
        trips, study = episodes(events)
        m.update(study)
        if policy["observeFieldOverride"]:
            eligible = m.get("field-recruit-eligible", 0)
            attempted = m.get("field-recruit-accepted", 0) + m.get("field-recruit-refused", 0)
            if eligible != m.get("fieldRecruitForecasts", 0) or attempted != (eligible if policy["fieldStrengthOverride"] else 0):
                raise ValueError(f"Field override trial is missing decision receipts: {cell}")
        if policy["budgetAwareRecruitment"] and policy["observeRecruitment"]:
            for kind in ("heavy_infantry", "light_infantry", "archers", "light_cavalry", "heavy_cavalry"):
                accepted = sum(m.get(f"standing-budget-{band}-{kind}", 0) for band in ("tight", "moderate", "surplus"))
                if accepted != m.get(f"trained-{kind}", 0):
                    raise ValueError(f"Budget-aware recruitment is missing an order receipt: {cell}, {kind}")
        if policy["observeMercenaryPay"]:
            accepted = m.get("earlyPay-accepted", 0) + m.get("earlyPay-refused", 0)
            if accepted != (m.get("earlyPay-needed", 0) if policy["earlyPayments"] else 0):
                raise ValueError(f"Early pay trial is missing transfer dispositions: {cell}")
        replacement = policy["archerReplacement"]
        if replacement != "off" and policy["observeRecruitment"]:
            replaced = m.get(f"standing-replaced-{replacement}", 0)
            archer_slots = m.get("standing-archer-slot", 0)
            fallbacks = m.get("standing-archer-fallback", 0)
            kind, troops = ("heavy_infantry", "6000") if replacement == "heavy" else ("light_infantry", replacement[6:])
            if (
                replaced + fallbacks != archer_slots // 4
                or replaced + m.get("trained-archers", 0) != archer_slots
                or replaced > m.get(f"trainedSize-{kind}-{troops}", 0)
            ):
                raise ValueError(f"Standing recruitment departed from every-fourth archer replacement: {cell}")
        if policy["heavyInfantrySchedule"]:
            counts = {k: v for k, v in m.items() if k.startswith("trained-")}
            heavy = counts.get("trained-heavy_infantry", 0)
            archers = counts.get("trained-archers", 0)
            if sum(counts.values()) != heavy + archers or not 0 <= heavy - 2 * archers <= 2:
                raise ValueError(f"Standing recruitment departed from the heavy infantry schedule: {counts}")
        if m.get("battles", 0) != v["fieldBattles"]:
            raise ValueError(cell)
        if m.get("cascade", 0) > m.get("defection", 0):
            raise ValueError("A cascade must also log a defection")
        if v["ending"].startswith("The Strategist lost control") and sum(
            count for k, count in m.items() if k.startswith("fall-")
        ) != 1:
            raise ValueError("Missing or duplicate seat loss")
        for line in (p / "primary.jsonl").read_text().splitlines()[1:-1]:
            snapshot = json.loads(line)
            if snapshot.get("round") in (100, 200) and "cities" in snapshot:
                m["cities" + str(snapshot["round"])] = snapshot["cities"]
        for turn in (100, 200):
            if v["round"] <= turn:
                m[f"cities{turn}"] = v["cities"]
            if f"cities{turn}" not in m:
                raise ValueError("Missing city checkpoint")
        steps = 0
        if v["winner"] == n:
            if invoke("verify", True) != (h, v):
                raise ValueError("Replay changed outcome")
            head, *orders, end = map(
                json.loads, (p / "win.orders").read_text().splitlines()
            )
            if head != h or end != v or orders[-1]["hash"] != v["finalStateHash"]:
                raise ValueError("Bad journal")
            steps = len(orders)
        r = dict(
            nation=n,
            seed=s,
            arm=a,
            policy=policy,
            stamp=stamp,
            source=h["engine"]["sourceHash"],
            verifiedSteps=steps,
            **v,
            metrics=m,
            crossings=trips,
        )
        (p / "result.json").write_text(json.dumps(r) + "\n")
        (p / "defences.json").write_text(json.dumps(b))
        p.rename(dest)
        print(n, s, a, v["cities"], steps, m, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["plan", "run", "report"])
    parser.add_argument(
        "--experiment", type=Path, default=Path("experiments/frontier.json")
    )
    parser.add_argument("--phase", choices=["pilot", "confirm", "fixed"])
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    args = parser.parse_args()
    spec = load(args.experiment)
    args.phase = args.phase or first_phase(spec)
    if args.output is None:
        args.output = Path("work") / args.phase
    from report import FRONTIER_PLAN

    if "gate" in spec and digest(args.experiment) != FRONTIER_PLAN:
        raise ValueError("Remove the historical gate from new plans. RULES.md applies.")
    cells = list(plan(spec, args.phase))
    if not cells:
        raise ValueError("Empty phase")
    if args.action == "report" and (args.shards != 1 or args.shard != 0):
        raise ValueError("Only report complete grids")
    cells = partition(cells, args.shard, args.shards)
    stamp = dict(
        plan=digest(args.experiment),
        engine=spec["engine"],
        adapter=digest(Path("adapter/Frontier.cs")),
        hooks=digest(Path("adapter/prepare.py")),
        phase=args.phase,
        control=spec["control"],
        candidate=spec.get("candidate", "guard"),
    )
    if spec.get("nativePressure"):
        from build import receipt
        stamp.update(receipt(spec), nativePressure=True, dataTree=spec["dataTree"])
    if spec.get("campaignTrials"):
        from build import receipt
        stamp.update(receipt(spec), campaignTrials=True, dataTree=spec["dataTree"])
    if args.action == "plan":
        print(json.dumps(stamp))
        print(json.dumps(profiles(spec), indent=2))
        print(*cells, sep="\n")
        return
    if args.action == "report":
        from report import report

        report(args.output, cells, stamp)
        return
    if args.phase == "confirm":
        from report import report

        pilot = args.output.parent / "pilot"
        verdict = report(pilot, list(plan(spec, "pilot")), dict(stamp, phase="pilot"))
        if not verdict["passed"]:
            raise ValueError(
                "Pilot did not clear the campaign check. Confirmation seeds remain reserved."
            )
    receipt = json.loads((game / "receipt.json").read_text())
    if receipt != {k: stamp[k] for k in ("engine", "adapter", "hooks")}:
        raise ValueError("Rebuild game for this experiment")
    args.output.mkdir(exist_ok=True, parents=True)
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(lambda c: run(c, spec, args.output, stamp), cells))


if __name__ == "__main__":
    main()
