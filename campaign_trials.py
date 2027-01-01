"""Run native Strategists against the remake with its original computer battle rules."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess


PAIRS = {"dacia": "dacia-thracia", "galatia": "galatia-bithynia", "illyria": "illyria-greece"}
LOSSES = {"Conquered", "Unpaid", "Unpopularity"}


def validate(spec):
    choices = spec["campaignTrials"]
    if spec.get("nativePressure") or not re.fullmatch("[a-f0-9]{40}", spec.get("dataTree", "")):
        raise ValueError("Pin the native campaign data; choose a single native adapter")
    if set(choices) != set(spec["arms"]) or spec.get("profiles") != {arm: {} for arm in choices}:
        raise ValueError("Specify a native profile for every arm")
    if spec["information"] != "player" or spec["general"] != "focus-v3":
        raise ValueError("Campaign trials require Focus v3 and player reports")
    for profile in choices.values():
        if (set(profile) - {"preservation", "tune", "pair"}
                or profile.get("preservation", "standard") not in {"standard", "conservative", "guarded"}
                or profile.get("pair") not in {None, "solo", "normal", "joint"}
                or not isinstance(profile.get("tune", ""), str)):
            raise ValueError(f"Invalid campaign profile: {profile}")
    if any(p.get("pair") for p in choices.values()):
        if (not set(spec["seeds"]) <= PAIRS.keys() or not all(p.get("pair") for p in choices.values())
                or len({(p.get("preservation"), p.get("tune")) for p in choices.values()}) != 1):
            raise ValueError("Match each pair on the same strategist settings")


def play(game, cell, spec, folder, dest, stamp):
    nation, seed, arm = cell
    choice = spec["campaignTrials"][arm]
    profile = {"name": arm, "preservation": choice.get("preservation", "standard"), "tune": choice.get("tune")}
    pair_mode = choice.get("pair")
    pair = PAIRS[nation] if pair_mode else None
    if pair:
        # All pair arms have identical strategist settings, including the profile name.
        profile["name"] = "pair-survival"
    rules = {"computerBattles": spec["computer"], "information": spec["information"],
             "repeatTurn": spec["repeat"] == "on", "computerPeace": "auto"}
    config = dict(nation=nation, seed=seed, profile=profile, rules=rules, pair=pair,
                  solo=pair_mode == "solo", jointAlliance=pair_mode == "joint")
    path = folder / "config.json"
    path.write_text(json.dumps(config) + "\n")
    command = ["dotnet", "rendered/lab/IC2.Experiments.dll", "campaign-trial",
               "--config", str(path), "--orders", str(folder / "campaign.orders.jsonl")]

    def invoke(extra=()):
        result = subprocess.run(command + list(extra), cwd=game, text=True, capture_output=True, timeout=1500)
        if result.returncode:
            raise RuntimeError(f"{cell}: {result.stdout} {result.stderr}")
        return json.loads(result.stdout)

    result = invoke()
    header = result["header"]
    reported_config = header["config"]
    # C# includes read-only convenience properties on these records.
    for key in ("profile", "rules"):
        if any(reported_config[key][k] != v for k, v in config[key].items()):
            raise ValueError(f"Incorrect {key} receipt: {cell}")
    if (any(reported_config[k] != config[k] for k in ("nation", "seed", "pair", "solo", "jointAlliance"))
            or header["battles"] != "focus-v3" or header["scenario"] != spec["scenario"]
            or header["ruleset"] != "classical-faithful"):
        raise ValueError(f"Incorrect campaign receipt: {cell}")
    expected_seats = pair.split("-") if pair and pair_mode != "solo" else [nation]
    if [seat["nation"] for seat in result["seats"]] != expected_seats:
        raise ValueError(f"Incorrect turn roster: {cell}")
    if result["steps"] < 1 or invoke(("--replay", "yes")) != result:
        raise ValueError(f"Campaign failed order replay: {cell}")

    opening_orders = {seat: Counter() for seat in expected_seats}
    with (folder / "campaign.orders.jsonl").open() as journal:
        next(journal)
        for _ in range(result["steps"]):
            step = json.loads(next(journal))
            if step["round"] < 26 and step["seat"] in opening_orders:
                opening_orders[step["seat"]].update(order.split()[0] for order in step["orders"])
    first = result["seats"][0]
    record = dict(nation=nation, seed=seed, arm=arm, stamp=stamp, source=spec["engine"],
                  verifiedSteps=result["steps"], metrics={}, openingOrderAttempts=opening_orders,
                  trial=result, cities=first["finalTowns"],
                  winner=result["winner"] if first["outcome"] == "Won" else None,
                  victoryStatus=result["verdict"], ending=first["outcome"])
    (folder / "result.json").write_text(json.dumps(record) + "\n")
    (folder / "defences.json").write_text("[]")
    # Keep raw journals in local runs only. The public workflow publishes the numerical receipt.
    folder.rename(dest)
    print(nation, seed, arm, [(seat["nation"], seat["outcome"], seat["round"], seat["finalTowns"]) for seat in result["seats"]], flush=True)


def summary(out, rows, verdict):
    lines = ["# Classical campaign trials", "",
             f"{len(rows)} completed campaigns, {sum(row['verifiedSteps'] for row in rows)} replayed seat steps.", "",
             "| Start | Seed | Arm | Seat | Outcome | Survival turn | Final towns | Peak towns | Conqueror | Alliance breaks |",
             "|---|---:|---|---|---|---:|---:|---:|---|---|"]
    for row in rows:
        result = row["trial"]
        breaks = ", ".join(map(str, result["allianceBreaks"])) or "—"
        for seat in result["seats"]:
            lines.append(f"| {row['nation']} | {row['seed']} | {row['arm']} | {seat['nation']} | {seat['outcome']} | "
                         f"{seat['round']} | {seat['finalTowns']} | {seat['peakTowns']} | {seat['conqueror'] or '—'} | {breaks} |")
    for arm, decision in verdict.get("comparisons", {}).items():
        lines.append(f"\n{arm}: first-seat mean town difference {decision['cityDelta']:+.2f}. "
                     f"campaign gate {'passed' if decision['passed'] else 'requires review'}.")
    lines += ["", "## Opening order attempts", "",
              "| Start | Seed | Arm | Seat | Propose alliance | Besiege | Recruit | Disband |",
              "|---|---:|---|---|---:|---:|---:|---:|"]
    for row in rows:
        for seat, orders in row["openingOrderAttempts"].items():
            counts = " | ".join(str(orders.get(verb, 0)) for verb in
                                ("propose-alliance", "besiege-city", "recruit-standing", "disband-unit"))
            lines.append(f"| {row['nation']} | {row['seed']} | {row['arm']} | {seat} | {counts} |")
    lines += ["", "These are submitted orders before turn 26. The journal includes refused orders.",
              "", "Towns are measured at seat loss or campaign end. Peak counts include the opening and every completed seat step.",
              "The general paired gate uses the first seat. Evaluate both seats for joint-alliance comparisons.",
              "", "[Campaign receipts](results.jsonl) · [Paired decision](decision.json)"]
    (Path(out) / "README.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return verdict
