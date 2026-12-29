"""From lab root run python results/issue-23/analyse.py development <results.jsonl>."""
import hashlib
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from profiles import profiles
from report import stats

phase, path = sys.argv[1:3]
service = sys.argv[3:] == ["service"]
directory = Path(__file__).parent
if service:
    directory = directory.parent / "issue-26"
file = directory / (phase + ".json")
spec = json.loads(file.read_text())
arms = spec["arms"]
nations = list(spec["seeds"])
expected = {(n, s, a) for n in nations for s in spec["seeds"][n] for a in arms}
rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
index = {(r["nation"], r["seed"], r["arm"]): r for r in rows}
assert len(rows) == len(index) and set(index) == expected
assert len({r["source"] for r in rows}) == 1
policies = profiles(spec)
for r in rows:
    assert r["stamp"]["plan"] == hashlib.sha256(file.read_bytes()).hexdigest()
    assert r["stamp"]["engine"] == spec["engine"]
    expected_policy = policies[r["arm"]].copy()
    if not service:
        expected_policy.pop("serviceOnArrival", None)  # introduced after the frozen #23 run
    assert r["policy"] == expected_policy
    assert (r["verifiedSteps"] > 0) == (r["winner"] == r["nation"])
    trips = r["crossings"]
    assert len(trips) == r["metrics"].get("opportunities", 0)
    assert len({(t["army"], t["origin"], t["dest"]) for t in trips}) == len(trips)
    assert sum(t["outcome"] == "landed" and 0 <= t["elapsed"] <= 20 for t in trips) == r["metrics"].get("onTime", 0)


def rate(n, d, pct=False):
    if not d:
        return "—"
    return f"{100*n/d:.1f}%" if pct else f"{n/d:.2f}"


def games(a, n=None):
    return [r for r in rows if r["arm"] == a and (not n or r["nation"] == n)]


def metrics(g):
    m = Counter()
    for r in g:
        m.update(r["metrics"])
    return m


def table(head):
    print("\n| " + " | ".join(head.split("/")) + " |")
    print("|" + "---|" * len(head.split("/")))


def line(*fields):
    print("| " + " | ".join(map(str, fields)) + " |")


print(f"## {phase.title()} results\n")
print(f"{len(rows)} games, {len(rows)//len(arms)} matched starts, {sum(r['verifiedSteps']>0 for r in rows)} wins verified over {sum(r['verifiedSteps'] for r in rows):,} replay steps.")
print("\nOn time means by elapsed round 20. The capped mean gives every late, abandoned or unfinished trip 21 rounds. A dash means no observations.")
table("Nation/Arm/On time/Rate/Landed/Late/Abandoned/Open/Mean landed/Capped/Wins/Near/Seats lost/Mean cities")
groups = [(n, a, games(a, n)) for n in [None]+nations for a in arms]
for n, a, g in groups:
    m = metrics(g)
    d, k, l = m["opportunities"], m["onTime"], m["landed"]
    assert d == l + m["abandoned"] + m["unfinished"]
    w, near, loss, cities = stats(g)[:4]
    line(n or "All", a, f"{k}/{d}", rate(k,d,True), l, l-k, m["abandoned"], m["unfinished"],
         rate(m["elapsed"],l), rate(m["capped"],d), w, near, loss, f"{cities:.2f}")

print("\n### Timing and expenditure\n\nTotals in passenger-rounds and talents. Other includes an occupied ship or no assigned ship. Construction spending covers the whole campaign, including straits and strike missions.")
table("Nation/Arm/Construction/Position/Supply/Repair/Other/Build cost/Supply cost/Repair cost/Total spent")
for n,a,g in groups:
    m = metrics(g)
    costs = [m["spend-"+k] for k in ("order-fleet","buy-fleet-supply","repair-fleet")]
    line(n or "All",a,*(m["wait-"+k] for k in ("construction","position","supply","repair")),
         sum(m["wait-"+k] for k in ("occupied","unassigned","other")), *costs, sum(costs))

print("\n### Paired results\n\nEach row compares the named arm to the current scheduler. Wins and seat losses show events only in the named arm and only in control. City change is the mean paired difference ± one standard error. The primary rate weights opportunities. Policies can change which later opportunities occur.")
table("Nation/Arm/Win only here/Win only control/Loss only here/Loss only control/City change")
base, candidate = spec["control"], spec["candidate"]
for n,a,g in groups:
    if a == base:
        continue
    pairs = [(r, index[r["nation"],r["seed"],base]) for r in g]
    diff = [r["cities"]-b["cities"] for r,b in pairs]
    changes = []
    for indicator in (lambda r:r["winner"]==r["nation"], lambda r:r["ending"].startswith("The Strategist lost control")):
        changes += [sum(indicator(x) and not indicator(y) for x,y in pairs),
                    sum(indicator(y) and not indicator(x) for x,y in pairs)]
    line(n or "All",a,*changes,f"{statistics.mean(diff):+.2f} ± {statistics.stdev(diff)/math.sqrt(len(g)):.2f}")

def signature(t):
    return tuple(t[k] for k in ("start","army","origin","dest","board","land","goal","delay"))

common = []
for r in games(base):
    first = [index[r["nation"],r["seed"],a]["crossings"][:1] for a in arms]
    if all(first) and len({signature(t[0]) for t in first}) == 1:
        common.append([t[0] for t in first])
print(f"\nFirst opportunities with identical start, army, shores, loading and landing tiles, target and delay across {("both" if service else "all three")} arms ({len(common)} starts).")
for i,a in enumerate(arms):
    hits = sum(t[i]["outcome"] == "landed" and t[i]["elapsed"] <= 20 for t in common)
    print(f"\n- {a} landed {hits}/{len(common)} on time.")
m = metrics(games(candidate))
b = metrics(games(base))
print("\nScheduling receipts (decisions can repeat on different turns)")
for k in ([] if service else ["build","reuse","wait","replan"]):
    print(f"\n- {k} {m['schedule-'+k]}")
x, y = [stats(games(a)) for a in [base,candidate]]
checks = {
    "Active": m["schedule-build"]+m["schedule-reuse"] > 0,
    "Completion": m["onTime"]*b["opportunities"] > b["onTime"]*m["opportunities"],
    "Wins": y[0]>=x[0], "Seats": y[2]<=x[2], "Cities": y[3]>=x[3],
}
if service:
    table("Nation/Arm/Boardings/Service windows/Improved stores/Improved condition/Serviced/Service waits per opportunity")
    def waits(c):
        return c["wait-supply"] + c["wait-repair"]
    for n,a,g in groups:
        c = metrics(g)
        line(n or "All",a,*(c["schedule-"+k] for k in ("boarding","service-window","supplied","repaired","serviced")),
             rate(waits(c),c["opportunities"]))
    checks["Active"] = m["schedule-serviced"] > 0
    checks["Completion"] = m["onTime"]*b["opportunities"] >= b["onTime"]*m["opportunities"]
    checks["Service waits"] = waits(m)*b["opportunities"] < waits(b)*m["opportunities"]
print("\nFrozen checks — " + ", ".join(k+" "+("pass" if v else "fail") for k,v in checks.items())+".")
print("\n**"+("Qualifies" if all(checks.values()) else "Does not qualify")+"**")
