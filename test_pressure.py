from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import json

import lab
import pressure
from report import report


class NativePressureTests(unittest.TestCase):
    def test_frozen_split(self):
        plan = lab.load(Path("experiments/issue-39.json"))
        fixed = lab.load(Path("experiments/issue-39-focus.json"))
        pilot = list(lab.plan(plan, "pilot"))
        confirm = list(lab.plan(plan, "confirm"))
        focus = list(lab.plan(fixed, "fixed"))
        self.assertEqual((32, 128, 24), tuple(map(len, (pilot, confirm, focus))))
        self.assertEqual(set(range(73109201, 73109217)), {s for _,s,_ in pilot})
        self.assertEqual(set(range(73109217, 73109281)), {s for _,s,_ in confirm})
        self.assertEqual(set(range(73109301, 73109313)), {s for _,s,_ in focus})
        self.assertEqual({"armenia", "macedonia"}, {n for n,_,_ in focus})
        self.assertEqual(plan["engine"], fixed["engine"])

    def test_reject_unjustified_activation_or_deferral(self):
        for text in ("  pressure: turn 1, active=True, treasury=20, limit=900, peak=1000, losses=1, net=-10, cities=4, largestEnemy=10",
                     "  city-loss reserve: turn 1, defer archers"):
            with self.assertRaises(ValueError):
                pressure.observe(text, True)

    def test_compare_verified_native_pair(self):
        spec = lab.load(Path("experiments/issue-39.json"))
        cells = [("armenia", 42, arm) for arm in spec["arms"]]
        stamp = dict(phase="pilot", nativePressure=True, engine=spec["engine"],
                     control="live", candidate="pressure")

        def fixture(cmd, **kwargs):
            player = cmd[cmd.index("--player")+1]
            header = dict(nation="armenia", seed=42, scenario="classical-mediterranean", information="player",
                          battleInformation="player", guard=True, mapPeace="auto", computerBattles="map",
                          repeatTurn=False, battles="focus-v3", strategist=player.replace("strategist", "3"),
                          engine={"sourceHash": "same"})
            end = dict(totalCities=334, cities=334, winner="armenia", victoryStatus="Won",
                       ending="won", finalStateHash="abc")
            lines = [json.dumps(header),json.dumps(end)]
            Path(cmd[cmd.index("--out")+1]).write_text("\n".join(lines))
            Path(cmd[cmd.index("--trace")+1]).write_text("")
            if "--verify-orders" in cmd:
                lines.insert(1, json.dumps({"hash": "abc"}))
                Path(cmd[cmd.index("--verify-orders")+1]).write_text("\n".join(lines))

        with tempfile.TemporaryDirectory() as tmp, patch("pressure.subprocess.run", side_effect=fixture) as calls:
            root = Path(tmp)
            for cell in cells:
                lab.run(cell, spec, root, stamp)
            self.assertEqual(4, calls.call_count)
            self.assertTrue(report(root, cells, stamp)["passed"])

    def test_defence_split(self):
        plan = lab.load(Path("experiments/issue-40.json"))
        fixed = lab.load(Path("experiments/issue-40-focus.json"))
        pilot = list(lab.plan(plan, "pilot"))
        confirm = list(lab.plan(plan, "confirm"))
        focus = list(lab.plan(fixed, "fixed"))
        self.assertEqual((48, 128, 36), (len(pilot), len(confirm), len(focus)))
        self.assertEqual(set(range(73110001, 73110017)), {s for _,s,_ in pilot})
        self.assertEqual(set(range(73110017, 73110081)), {s for _,s,_ in confirm})
        self.assertEqual(set(range(73110101, 73110113)), {s for _,s,_ in focus})
        self.assertEqual({"live", "defence"}, {arm for _,_,arm in confirm})
        self.assertEqual(plan["engine"], fixed["engine"])

    def test_exceptions_need_active_pressure_and_evidence(self):
        start = "  pressure: turn 25, active=True, treasury=-800, limit=900, peak=1000, losses=1, net=-10, cities=4, largestEnemy=10\n"
        order = "  reserve exception: turn 25 defence town=abdera enemy=8700 friendly=0 origin=pella price=600 remaining=95 reserve=491 accepted=True"
        trace = start + order
        self.assertEqual(1, pressure.observe(trace, True, True)["defence"])
        self.assertEqual(1, pressure.observe(trace.replace("accepted=True", "accepted=False"), True, True)["refused"])
        for bad in (order, trace.replace("friendly=0", "friendly=8700"),
                    trace.replace("defence town=abdera", "growth from=4 to=4"), trace.replace("remaining=95", "remaining=-1")):
            with self.assertRaises(ValueError):
                pressure.observe(bad, True, True)
