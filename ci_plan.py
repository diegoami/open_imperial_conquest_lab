"""Resolve a reviewed plan from main, never from free-form issue content."""

import json
import os
from pathlib import Path
import re
import subprocess

from lab import first_phase, load, plan


def choose(paths):
    issues = [
        p for p in paths if re.fullmatch(r"experiments/issue-[1-9][0-9]*\.json", p)
    ]
    if len(issues) > 1:
        raise ValueError("Merge one new issue plan per push. Dispatch each manually.")
    if issues:
        return issues[0]
    if any(
        p.startswith(
            ("adapter/", ".github/workflows/compare", ".github/workflows/phase")
        )
        or p
        in {
            "experiments/smoke.json",
            "lab.py",
            "profiles.py",
            "build.py",
            "report.py",
            "ci_plan.py",
        }
        for p in paths
    ):
        return "experiments/smoke.json"
    return ""


def main():
    request = os.environ.get("PLAN", "")
    if not request:
        before = os.environ["BEFORE"]
        after = os.environ["GITHUB_SHA"]
        paths = subprocess.check_output(
            ["git", "diff", "--name-only", "--diff-filter=AM", before, after], text=True
        ).splitlines()
        request = choose(paths)
    if not request:
        return
    if not re.fullmatch(r"experiments/[a-z0-9-]+\.json", request):
        raise ValueError("Expected experiments/name.json")
    spec = load(Path(request))
    # Keep each automatic worker at or below issue 4's 120 campaigns where possible.
    total = sum(1 for _ in plan(spec, first_phase(spec)))
    default = 8 if spec.get("nativePressure") else min(16, max(4, (total + 119) // 120))
    shards = int(os.environ.get("SHARDS") or default)
    if not 1 <= shards <= 16:
        raise ValueError("Choose 1 to 16 shards")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print("plan=" + request, file=out)
        print("revision=" + spec["engine"], file=out)
        first = first_phase(spec)
        print("first=" + first, file=out)
        for phase, name in ((first, "pilot"), ("confirm", "confirm")):
            # A fixed trial has one phase and no confirmation.
            count = 0 if first == "fixed" and name == "confirm" else len(list(plan(spec, phase)))
            size = min(count, shards)
            print(name + "=" + json.dumps(list(range(size))), file=out)


if __name__ == "__main__":
    main()
