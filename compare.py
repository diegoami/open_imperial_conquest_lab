"""Cross-engine export: aligned seed labels, never a cross-engine adoption test."""

from pathlib import Path
import csv, json, argparse, html
from lab import load, digest
from openic2 import REV, ARMS


def export(plan, lab, trial, dest):
    spec = load(plan)
    out = []
    for engine, file, arms in [
        ("OIC", lab, spec["arms"]),
        ("OpenIC2", trial, spec.get("openic2", ARMS)),
    ]:
        cells = {(n, seeds[0], a) for n, seeds in spec["seeds"].items() for a in arms}
        for line in file.read_text().splitlines():
            r = json.loads(line)
            n, s, a = r["nation"], r["seed"], r["arm"]
            cells.remove((n, s, a))
            meta = r.get("stamp", r)
            if meta["plan"] != digest(plan) or meta["engine"] != (
                spec["engine"] if engine == "OIC" else REV
            ):
                raise ValueError("Mismatched inputs")
            if engine == "OIC":
                state = (
                    "WON"
                    if r["winner"] == n
                    else (
                        "lost"
                        if r["ending"].startswith("The Strategist lost control")
                        else "time" if r["victoryStatus"] == "Expired" else "other"
                    )
                )
                steps = r["verifiedSteps"]
            else:
                state = r["outcome"]
                steps = r["verifiedTurns"]
            if state == "WON" and steps <= 0:
                raise ValueError("Missing replay")
            out.append(
                dict(
                    engine=engine,
                    revision=meta["engine"],
                    arm=a,
                    nation=n,
                    seed=s,
                    outcome=state,
                    cities=r["cities"],
                    turn=r["round"],
                    near=int(state == "time" and 300 <= r["cities"] <= 333),
                    replayed=int(steps > 0),
                )
            )
        if cells:
            raise ValueError("Missing cells")
    dest.mkdir(exist_ok=True, parents=True)
    with (dest / "campaigns.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out[0], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    return out


def site(rows, dest):
    import collections, statistics

    groups = collections.defaultdict(list)
    for r in rows:
        groups[r["engine"], r["arm"]].append(r)
    page = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Open Imperial Conquest Lab</title>
<style>body{background:#f8f6ef;color:#142e31;font:16px/1.5 system-ui;margin:5% auto;padding:0 4%;max-width:1080px}b,a{color:#006855}h1,h2{font-family:Georgia,serif;line-height:1.1}h1{font-size:clamp(34px,5vw,62px);margin:14px 0}h2{font-size:28px;margin-top:44px}section{overflow:auto}table{width:100%;border-collapse:collapse;white-space:nowrap}th,td{text-align:right;padding:.7rem;border-bottom:1px solid #becbc6}th:first-child,td:first-child{text-align:left}th{background:#184647;color:white}td.win{color:#006855;background:#d5ecde;font-weight:bold}td.lost{color:#853518;background:#f8e6d9}p{max-width:72ch}</style>
<b>OPEN IMPERIAL CONQUEST LAB &nbsp; / &nbsp; 01</b><h1>Frontier campaign trials</h1>
<p>One opening per nation. Both engines use player reports, Focus v3 and formula battles between computers. Compare strategies within each engine. Identical seed labels do not imply identical random events.</p>
<a href="campaigns.csv">Download CSV</a> · <a href="https://github.com/diegoami/open_imperial_conquest_lab">Methods and replay evidence</a>"""
    for engine in dict.fromkeys(r["engine"] for r in rows):
        arms = [a for e, a in groups if e == engine]
        page += f"<h2>{engine}</h2><section><table><tr><th>Strategy</th><th>Wins</th><th>Near</th><th>Lost</th><th>Mean cities</th><th>Verified wins</th></tr>"
        for a in arms:
            g = groups[engine, a]
            page += f"""<tr><td>{a}</td><td>{sum(r['outcome']=='WON' for r in g)} / {len(g)}</td><td>{sum(r['near'] for r in g)}</td><td>{sum(r['outcome']=='lost' for r in g)}</td><td>{statistics.mean(r['cities'] for r in g):.1f}</td><td>{sum(r['replayed'] for r in g)}</td></tr>"""
        page += (
            "</table></section><h3>Final cities</h3><section><table><tr><th>Nation</th><th>Seed</th>"
            + "".join(f"<th>{a}</th>" for a in arms)
            + "</tr>"
        )
        for r in groups[engine, arms[0]]:
            page += f"""<tr><td>{html.escape(r['nation'].title())}</td><td>{r['seed']}</td>"""
            for a in arms:
                cell = next(x for x in groups[engine, a] if x["nation"] == r["nation"])
                state = {"WON": "win", "lost": "lost", "time": "time"}.get(
                    cell["outcome"], "other"
                )
                page += f"""<td class="{state}">{cell['cities']} · {state}</td>"""
            page += "</tr>"
        page += "</table></section>"
    page += "<p>Near means 300–333 cities at the deadline. Lost means the seat was lost. All games count toward the mean.</p></html>"
    (dest / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--experiment", type=Path, default=Path("experiments/frontier.json"))
    p.add_argument("--oic", type=Path, default=Path("work/pilot/tables/results.jsonl"))
    p.add_argument(
        "--openic2", type=Path, default=Path("work/open-pilot/tables/results.jsonl")
    )
    p.add_argument("--out", type=Path, default=Path("work/site"))
    a = p.parse_args()
    site(export(a.experiment, a.oic, a.openic2, a.out), a.out)
