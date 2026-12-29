"""Public scenario trials against a pinned release, with independent victory replays."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from statistics import mean
import subprocess
from sys import path as module_path


module_path.insert(0, str(Path(__file__).resolve().parents[1]))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read_plan(path):
    spec = json.loads(path.read_text())
    for name in ("engine", "data_tree"):
        if not re.fullmatch(r"[a-f0-9]{40}", spec[name]):
            raise ValueError(f"{name} must be pinned")
    candidate = spec.get("candidate_engine")
    if candidate is not None and (not re.fullmatch(r"[a-f0-9]{40}", candidate) or candidate == spec["engine"]
                                  or not spec.get("fleet_receipts") or spec.get("early_pay_trial")):
        raise ValueError("Expected distinct pinned fleet policies")
    if any(type(spec.get(flag, False)) is not bool for flag in ("inventory", "verify_all", "fleet_receipts", "early_pay_trial")):
        raise ValueError("Invalid trial mode")
    seeds = []
    for scenario, seats in spec["seeds"].items():
        if not re.fullmatch(r"[a-z0-9-]+", scenario) or not seats:
            raise ValueError("Invalid scenario")
        for seat, starts in seats.items():
            if not re.fullmatch(r"[a-z0-9_-]+", seat) or not starts:
                raise ValueError("Invalid seat")
            seeds.extend(starts)
    if not seeds or len(set(seeds)) != len(seeds) or not all(type(s) is int and 0 < s < 2**31 for s in seeds):
        raise ValueError("Expected distinct positive seeds")
    return spec


def cells(spec):
    return [(scenario, seat, seed, policy) for scenario, seats in spec["seeds"].items()
            for seat, seeds in seats.items() for seed in seeds for policy in revisions(spec)]


def revisions(spec):
    choices = {"released": spec["engine"]}
    if "candidate_engine" in spec:
        choices["quarterly-fleet"] = spec["candidate_engine"]
    if spec.get("early_pay_trial"):
        choices["early-pay"] = spec["engine"]
    return choices


def git(cwd, *args):
    return subprocess.check_output(["git", "-C", str(cwd), *args], text=True).strip()


def cell_name(cell):
    scenario, seat, seed, policy = cell
    return f"{scenario}/{seat}-{seed}-{policy}"


def run_cell(cell, spec, source, root, receipt):
    scenario, seat, seed, policy = cell
    folder = root / cell_name(cell)
    folder.mkdir(parents=True, exist_ok=False)
    command = [
        "dotnet", "rendered/regional/IC2.Experiments.dll", "observe-strategist",
        "--scenario", scenario, "--seat", seat, "--seed", str(seed),
        "--battles", "focus-v3", "--information", "player", "--computer-battles",
        "formula", "--repeat-turn", "on",
    ]
    row = dict(scenario=scenario, seat=seat, seed=seed, policy=policy, receipt=receipt, replays=0)

    def invoke(name, extra=()):
        out = folder / f"{name}.jsonl"
        with (folder / f"{name}.log").open("w") as log:
            subprocess.run(command + ["--out", str(out), *extra], cwd=source, check=True,
                           stdout=log, stderr=subprocess.STDOUT, timeout=1200,
                           env=dict(os.environ, LAB_REGIONAL_POLICY=policy,
                                    LAB_REGIONAL_NATION=seat,
                                    LAB_FLEET_RECEIPTS="true" if spec.get("fleet_receipts") else "false"))
        lines = out.read_text().splitlines()
        head, ending = json.loads(lines[0]), json.loads(lines[-1])
        if (head["scenario"], head["nation"], head["seed"], head["policy"]) != cell:
            raise ValueError("Incorrect campaign identity")
        if (head["engine"]["commit"] != revisions(spec)[policy]
                or head["engine"]["modified"] != (spec.get("fleet_receipts", False) or spec.get("early_pay_trial", False))
                or head["strategist"] != "3" or not head["guard"] or head["battles"] != "focus-v3"
                or head["information"] != "player" or head["battleInformation"] != "player"
                or head["computerBattles"] != "formula" or not head["repeatTurn"] or head["mapPeace"] != "auto"):
            raise ValueError("Incorrect released policy or rules receipt")
        for path, checksum in head["inputs"].items():
            if digest(source / path) != checksum:
                raise ValueError("Incorrect game input checksum")
        return head, ending

    try:
        row["header"], row["ending"] = invoke("primary")
        if row["ending"]["winner"] == seat or spec.get("verify_all"):
            journal = folder / "verification.orders"
            if invoke("verified", ["--verify-orders", str(journal)]) != (row["header"], row["ending"]):
                raise ValueError("Replayed campaign changed")
            lines = journal.read_text().splitlines()
            if (json.loads(lines[0]) != row["header"] or json.loads(lines[-1]) != row["ending"]
                    or json.loads(lines[-2])["hash"] != row["ending"]["finalStateHash"]):
                raise ValueError("Incomplete or divergent order journal")
            row["replays"] = len(lines) - 2
            row["orderJournal"] = digest(journal)
        if spec.get("fleet_receipts"):
            row["crossings"], row["fleet"] = fleet_receipts(folder / "primary.log")
        if spec.get("early_pay_trial"):
            metrics = Counter()
            for line in (folder / "primary.log").read_text().splitlines():
                if line.startswith("payprobe,"):
                    _, _, _, event, amount = line.split(",")
                    metrics[event] += 1
                    metrics[event + "-amount"] += int(amount)
            if policy == "early-pay" and metrics["needed"] != metrics["accepted"] + metrics["refused"]:
                raise ValueError("Incomplete payment receipts")
            row["payments"] = dict(metrics)
        row["status"] = "complete"
    except subprocess.TimeoutExpired:
        row["status"] = "timeout"
    except (subprocess.CalledProcessError, ValueError, KeyError, IndexError, OSError) as exc:
        row["status"] = "error"
        row["error"] = f"{type(exc).__name__}: {exc.args[0]}" if isinstance(exc, (ValueError, KeyError)) else type(exc).__name__
    (folder / "result.json").write_text(json.dumps(row, sort_keys=True) + "\n")
    print(*cell, row["status"], row.get("ending", {}).get("round", ""), flush=True)


def fleet_receipts(path):
    from crossings import episodes

    events = [line.rstrip().split(",")[1:] for line in path.read_text().splitlines() if line.startswith("fleetprobe,")]
    records, metrics = episodes(events)
    advances = {facts[0] for _, subject, action, *facts in events if subject == "choice" and action == "prepared"}
    orders = {facts[0] for _, subject, action, *facts in events if subject == "choice" and action == "ordered"}
    boarded = {facts[0] for _, subject, action, *facts in events if subject == "choice" and action == "first-boarding"}
    metrics["prepared-boarded"] = len(advances & boarded)
    metrics["prepared-ordered"] = len(advances & orders)
    metrics["prepared-order-boarded"] = len(advances & orders & boarded)
    metrics["orders-unused"] = len(orders - boarded)
    metrics["rounds-to-first-boarding"] = sum(int(facts[1]) for _, subject, action, *facts in events
                                               if subject == "choice" and action == "first-boarding")
    return records, metrics


def report(spec, plan, artifacts, output):
    rows = [json.loads(p.read_text()) for p in sorted(artifacts.glob("*/*/result.json"))]
    expected = set(cells(spec))
    actual = {(r["scenario"], r["seat"], r["seed"], r["policy"]) for r in rows}
    if expected != actual or len(rows) != len(expected):
        raise ValueError(f"Incomplete or duplicated grid; missing {len(expected - actual)}, extra {len(actual - expected)}")
    if len({json.dumps(r["receipt"], sort_keys=True) for r in rows}) != 1:
        raise ValueError("Mixed source or policy receipts")
    receipt = rows[0]["receipt"]
    if (receipt["plan"], receipt["engine"], receipt["data"]) != (digest(plan), spec["engine"], spec["data_tree"]):
        raise ValueError("Mismatched plan or source")
    if spec.get("candidate_engine") and receipt.get("candidate") != spec["candidate_engine"]:
        raise ValueError("Mismatched plan or source")
    for r in rows:
        if r["status"] != "complete":
            continue
        if (r["ending"]["winner"] == r["seat"] or spec.get("verify_all")) and r["replays"] == 0:
            raise ValueError("Unverified result")
    output.mkdir(parents=True, exist_ok=False)
    (output / "results.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    (output / "experiment.json").write_bytes(plan.read_bytes())
    (output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    probes = sorted(artifacts.rglob("openings.jsonl"))
    if spec.get("inventory"):
        if len(probes) != 1:
            raise ValueError("Expected one opening audit")
        (output / "openings.jsonl").write_bytes(probes[0].read_bytes())
    groups = defaultdict(list)
    for r in rows:
        groups[(r["scenario"], r["policy"], "All seats")].append(r)
        groups[(r["scenario"], r["policy"], r["seat"])].append(r)
    lines = ["# Released Strategist", "",
             f"{len(rows)} planned games, {sum(r['status'] == 'complete' for r in rows)} complete, "
             f"{sum(r['replays'] > 0 for r in rows)} verified order replays.", "",
             "| Scenario | Policy | Seat | Complete / planned | Wins | Near wins | Lost seats | Mean final cities | Map share | Mean rounds |",
             "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]

    def near(r):
        end = r["ending"]
        if not (end["winner"] is None and (end["victoryStatus"] == "Expired" or "limit" in end["ending"])):
            return False
        if r["header"]["victory"] == "Domination":
            return end["wars"] > 0 and 0 < end["hostileTowns"] <= max(1, end["totalCities"] // 10)
        return end["cities"] * 10 >= end["totalCities"] * 9

    for (scenario, policy, seat), group in groups.items():
        finished = [r for r in group if r["status"] == "complete"]
        n = len(finished)
        wins = sum(r["ending"]["winner"] == r["seat"] for r in finished)
        close = sum(map(near, finished))
        falls = sum(r["ending"]["seatFall"] in ("Unpaid", "Unpopularity", "Conquered") for r in finished)
        cities = f"{mean(r['ending']['cities'] for r in finished):.2f}" if n else "—"
        share = f"{mean(r['ending']['cities'] / r['ending']['totalCities'] for r in finished):.1%}" if n else "—"
        rounds = f"{mean(r['ending']['round'] for r in finished):.1f}" if n else "—"
        lines.append(f"| {scenario} | {policy} | {seat} | {n}/{len(group)} | {wins} | {close} | {falls} | {cities} | {share} | {rounds} |")
    failures = [r for r in rows if r["status"] != "complete"]
    if failures:
        lines += ["", "## Campaigns with no verified result", ""]
        lines += [f"- {r['scenario']}/{r['seat']}, seed {r['seed']} · {r['status']}" for r in failures]
    lines += ["", "Near wins are descriptive. At expiry they require at least 90% of all towns for total conquest, "
              "or an active war and at most 10% of map towns still held by hostiles for domination. Means include "
              "completed seats that were lost. Unresolved cells are listed separately.", "",
              "[Campaign records](results.jsonl) · [Frozen grid](experiment.json) · [Build receipt](receipt.json)"]
    (output / "README.md").write_text("\n".join(lines) + "\n")
    print(lines[2])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("plan", "run", "report"))
    parser.add_argument("plan", type=Path)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--candidate-source", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--artifacts", type=Path)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    args = parser.parse_args()
    spec = read_plan(args.plan)
    if args.action == "plan":
        total = len(cells(spec))
        count = min(16, total, max(8, (total + 19) // 20))
        print(f"engine={spec['engine']}")
        print(f"candidate={spec.get('candidate_engine', '')}")
        print(f"fleets={str(spec.get('fleet_receipts', False)).lower()}")
        print(f"early_pay={str(spec.get('early_pay_trial', False)).lower()}")
        print(f"matrix={json.dumps(list(range(count)))}")
        print(f"shards={count}")
        return
    if args.action == "report":
        report(spec, args.plan, args.artifacts, args.output)
        return
    if not 0 <= args.shard < args.shards <= len(cells(spec)):
        raise ValueError("Invalid shard")
    source = args.source.resolve()
    sources = {"released": source}
    if spec.get("early_pay_trial"):
        sources["early-pay"] = source
    if "candidate_engine" in spec:
        sources["quarterly-fleet"] = args.candidate_source.resolve()
    root = args.output.resolve()
    root.mkdir(parents=True, exist_ok=False)
    for policy, revision in revisions(spec).items():
        checkout = sources[policy]
        if (git(checkout, "rev-parse", "HEAD"), git(checkout, "rev-parse", "HEAD:data")) != (revision, spec["data_tree"]):
            raise ValueError("Incorrect git source or data tree")
        status = subprocess.check_output(["git", "-C", str(checkout), "status", "--porcelain", "--", "src", "data"], text=True)
        touched = {line[3:] for line in status.splitlines()}
        allowed = set()
        if spec.get("early_pay_trial"):
            allowed.update(("src/IC2.Strategist/Strategist.cs", "src/IC2.Strategist/LabEarlyPayProbe.cs",
                            "src/IC2.Engine/Economy/QuarterlyEconomySystem.cs"))
        if spec.get("fleet_receipts"):
            allowed.update("src/IC2.Strategist/" + name for name in ("Strategist.cs", "Ferries.cs", "LabFleetProbe.cs"))
            if policy == "quarterly-fleet":
                allowed.add("src/IC2.Strategist/FleetPreparation.cs")
        if touched != allowed:
            raise ValueError("Unexpected game changes")
    receipt = dict(engine=spec["engine"], data=spec["data_tree"], plan=digest(args.plan), lab=git(Path.cwd(), "rev-parse", "HEAD"),
                   adapter=digest(Path(__file__).with_name("prepare.py")),
                   probe=digest(Path(__file__).with_name("OpeningProbe.cs")))
    if "candidate_engine" in spec:
        receipt.update(candidate=spec["candidate_engine"], fleet_probe=digest(Path(__file__).with_name("FleetProbe.cs")))
    if spec.get("early_pay_trial"):
        receipt["pay_probe"] = digest(Path(__file__).with_name("EarlyPayProbe.cs"))
    if args.shard == 0 and spec.get("inventory"):
        subprocess.run(["dotnet", "rendered/regional/IC2.Experiments.dll", "regional-openings",
                        "--out", str(root / "openings.jsonl")], cwd=source, check=True, timeout=1200)
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda cell: run_cell(cell, spec, sources[cell[3]], root, receipt), cells(spec)[args.shard::args.shards]))


if __name__ == "__main__":
    main()
