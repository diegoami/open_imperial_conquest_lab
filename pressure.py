"""Native Guard and pressure profiles, using only the pinned game runner."""
import json
import re
import subprocess


def observe(text, candidate, defence=False):
    active = set()
    states = []
    first = None
    for line in text.splitlines():
        if line.startswith("  pressure: "):
            turn, rest = line.split(", ", 1)
            fields = dict(field.split("=") for field in rest.split(", "))
            enabled = fields["active"] == "True"
            if enabled:
                money, limit, peak, losses, net, cities, enemy = (
                    int(fields[k]) for k in ("treasury", "limit", "peak", "losses", "net", "cities", "largestEnemy")
                )
                if not (enemy > 0 and limit > 0 and -2*money >= limit and
                        ((losses > 0 and limit < peak) or (net < 0 and enemy >= 2*cities))):
                    raise ValueError("Unexpected reserve activation")
                active.add(int(turn.split()[-1]))
            states.append(enabled)
        elif line.startswith("  city-loss reserve: ") and first is None:
            first = line.strip()
    deferred = re.findall(r"^  city-loss reserve: turn (\d+),", text, re.M)
    if (states and not candidate) or any(int(t) not in active for t in deferred):
        raise ValueError("Unexpected deferral")
    growth = cover = refused = 0
    for line in text.splitlines():
        if not line.startswith("  reserve exception: "):
            continue
        _, _, _, turn, reason, *data = line.split()
        fields = dict(x.split("=") for x in data)
        if not defence or int(turn) not in active or not 0 <= int(fields["remaining"]) < int(fields["reserve"]):
            raise ValueError("Exception outside active reserve")
        if reason == "growth":
            if int(fields["to"]) <= int(fields["from"]):
                raise ValueError("No net expansion")
        elif reason == "defence":
            if int(fields["enemy"]) <= int(fields["friendly"]):
                raise ValueError("Town already covered")
        else:
            raise ValueError("Unknown exception")
        if fields["accepted"] == "False":
            refused += 1
        elif fields["accepted"] != "True":
            raise ValueError("Missing order receipt")
        elif reason == "growth":
            growth += 1
        else:
            cover += 1
    return dict(growth=growth, defence=cover, refused=refused,
                checks=len(states), active=len(active), deferrals=len(deferred), first=first,
                releases=sum(a and not b for a, b in zip(states, states[1:])))


def play(game, cell, folder, dest, stamp):
    nation, seed, arm = cell
    candidate = arm != "live"
    player = "strategist-" + arm if candidate else "strategist"

    def run(name, replay):
        out = folder / (name + ".jsonl")
        cmd = ["dotnet", "rendered/lab/IC2.Experiments.dll", "observe-strategist",
               "--scenario", "classical-mediterranean", "--seat", nation, "--seed", str(seed),
               "--player", player, "--battles", "focus-v3", "--information", "player",
               "--computer-battles", "map", "--repeat-turn", "off", "--map-peace", "auto",
               "--out", str(out), "--trace", str(folder / (name + ".trace"))]
        if replay:
            cmd += ["--verify-orders", str(folder / "win.orders")]
        subprocess.run(cmd, check=True, cwd=game, timeout=1200)
        data = out.read_text().splitlines()
        return json.loads(data[0]), json.loads(data[-1])

    head, end = run("primary", False)
    expected = dict(nation=nation, seed=seed, scenario="classical-mediterranean", information="player",
                    battleInformation="player", guard=True, mapPeace="auto", computerBattles="map",
                    repeatTurn=False, battles="focus-v3", strategist="3-" + arm if candidate else "3")
    if any(head[k] != value for k, value in expected.items()) or end["totalCities"] != 334:
        raise ValueError("Unexpected campaign profile")
    trace = (folder / "primary.trace").read_text()
    metrics = observe(trace, candidate, arm == "defence")
    steps = 0
    if end["winner"] == nation:
        if end["cities"] != 334 or run("verify", True) != (head, end):
            raise ValueError("Win failed verification")
        h, *orders, v = map(json.loads, (folder / "win.orders").read_text().splitlines())
        if h != head or v != end or orders[-1]["hash"] != end["finalStateHash"]:
            raise ValueError("Bad winning journal")
        steps = len(orders)
    if end["ending"].startswith("The Strategist lost control"):
        terminal = trace.split("  terminal: ", 1)[-1].lower()
        metrics["fall"] = next((reason for word, reason in [
            ("not been paid", "debt"), ("unpopularity", "unity"), ("conquer", "conquest")
        ] if word in terminal), "other")
    record = dict(nation=nation, seed=seed, arm=arm, policy=expected, stamp=stamp,
                  source=head["engine"]["sourceHash"], verifiedSteps=steps, metrics=metrics, **end)
    (folder / "result.json").write_text(json.dumps(record) + "\n")
    (folder / "defences.json").write_text("[]")
    folder.rename(dest)
    print(nation, seed, arm, end["cities"], steps, metrics, flush=True)


def summary(out, rows, stamp, verdict, stats):
    lines = ["# Native pressure " + stamp["phase"], "", "Game " + stamp["engine"],
             "", "| Nation | Arm | Games | Wins | Near | Lost | Mean cities | Debt | Active | Deferred |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    arms = list(dict.fromkeys(r["arm"] for r in rows))
    for n in ["All", *sorted({r["nation"] for r in rows})]:
        for arm in arms:
            group = [r for r in rows if r["arm"] == arm and n in ("All", r["nation"])]
            wins, near, lost, mean = stats(group)[:4]
            debt = sum(r["metrics"].get("fall") == "debt" for r in group)
            active, deferred = [sum(r["metrics"][k] for r in group) for k in ("active", "deferrals")]
            lines.append(f"| {n} | {arm} | {len(group)} | {wins} | {near} | {lost} | {mean:.2f} | {debt} | {active} | {deferred} |")
    if "defence" in arms:
        actions = [r["metrics"] for r in rows if r["arm"] == "defence"]
        lines += ["", "D exceptions: " + ", ".join(
            f"{key} {sum(m[key] for m in actions)}" for key in ("growth", "defence", "refused"))]
    lines += ["", f"Paired gate passed = {verdict['passed']}. Review behaviour and national effects separately.",
              "Near covers 300–333 cities at expiry. Active and deferred count recruitment batches.",
              "Native traces omit defence telemetry. See [records](results.jsonl) and [decision](decision.json)."]
    (out / "README.md").write_text("\n".join(lines)+"\n")
    print("\n".join(lines))
    return verdict
