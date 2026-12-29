import json, tempfile, unittest
from pathlib import Path
import lab, report, openic2


class LabTests(unittest.TestCase):
    def setUp(self):
        self.spec = lab.load(Path("experiments/frontier.json"))
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_frozen_split(self):
        pilot = list(lab.plan(self.spec, "pilot"))
        hold = list(lab.plan(self.spec, "confirm"))
        self.assertEqual((len(pilot), len(hold)), (18, 36))
        self.assertFalse({x[1] for x in pilot} & {x[1] for x in hold})

    def test_fixed_trial_plays_every_seed(self):
        spec = lab.load(Path("experiments/guard-large.json"))
        cells = list(lab.plan(spec, "fixed"))
        self.assertEqual((len(cells), len(set(cells))), (480, 480))
        self.assertFalse({c[1] for c in cells} & set(sum(self.spec["seeds"].values(), [])))
        for phase, plan in (("pilot", spec), ("confirm", spec), ("fixed", self.spec)):
            with self.assertRaises(ValueError):
                list(lab.plan(plan, phase))

    def test_repeated_seed(self):
        path = self.root / "spec"
        self.spec["seeds"]["rome"] = self.spec["seeds"]["media"]
        path.write_text(json.dumps(self.spec))
        with self.assertRaises(ValueError):
            lab.load(path)

    def test_attack_chain_and_prior(self):
        log = self.root / "test.log"
        log.write_text(
            "end,2,a,12,False,shop,b:21:9:war:0.72|c:20:8:peace:0.88\nfield,2,a,b,False,110,False\nfield,3,a,c,False,22,True\ndesert,3,d,55\n"
        )
        m, b = lab.collect(log)
        self.assertEqual([x[3] for x in b], [1, 2])
        self.assertEqual(b[1][-4:], ["20", "8", "peace", "0.88"])
        self.assertEqual((m["caught"], m["deserters"], m["fieldMen"]), (1, 55, 132))

    def test_training_hiring_and_roster_are_counted_separately(self):
        log = self.root / "recruitment.log"
        log.write_text(
            "training,1,heavy_infantry,6000,600\n"
            "training,1,archers,3500,68,17\n"
            "hiring,1,light_infantry\n"
            "roster,1,a,8,2,3,20000,6000,9000\n"
        )
        metrics, defences = lab.collect(log)
        self.assertEqual(defences, [])
        self.assertEqual(metrics, {
            "trained-heavy_infantry": 1, "trained-archers": 1, "trainedTroops": 9500, "trainingSpend": 668,
            "trainedSize-heavy_infantry-6000": 1, "trainedSize-archers-3500": 1, "trainingQuarterlyPay": 17,
            "hired-light_infantry": 1, "rosterObservations": 1, "rosterSlots": 8, "rosterHeavySlots": 2,
            "rosterArcherSlots": 3, "rosterTroops": 20000, "rosterHeavyTroops": 6000, "rosterArcherTroops": 9000,
        })

    def test_passenger_crossing_keeps_unfinished_and_late_landings(self):
        log = self.root / "fleet.log"
        log.write_text("passenger-crossing,40,s44,opened,1,2,17,26,13,18500,4700,950,24\n"
                       "passenger-crossing,64,s44,landed\nfleet-expense,42,order-fleet,370\n")
        receipt = {}
        metrics, _ = lab.collect(log, receipt)
        self.assertEqual(metrics["fleet-spend-order-fleet"], 370)
        opening = {key: value for key, value in receipt.items() if key != "landed"}
        cases = [
            (opening, receipt),
            (opening | {"landed": 65}, opening),
            (opening, receipt | {"army": "s45"}),
        ]
        rows = [dict(nation="greece", seed=seed, arm=arm, crossing=record)
                for seed, pair in enumerate(cases) for arm, record in zip(("control", "candidate"), pair, strict=True)]
        result = report.passenger_crossings(rows, "control", "candidate")
        self.assertEqual((result["matched"], result["controlLanded"], result["candidateLanded"], result["gained"]),
                         (2, 0, 1, 1))

    def test_no_partial_grid(self):
        with self.assertRaises(ValueError):
            report.report(self.root, [("media", 31, "stock")], {})

    def test_gate(self):
        rows = [
            dict(
                nation="rome",
                seed=i,
                arm=a,
                winner="rome" if a == "guard" else None,
                cities=334 if a == "guard" else 150,
                victoryStatus="Expired",
                ending="time",
                metrics={},
            )
            for i in range(18)
            for a in ("local", "guard")
        ]
        self.assertTrue(report.pair(rows, "local", "guard", True)["passed"])
        rows[-1].update(winner=None, ending="The Strategist lost control of Rome")
        self.assertFalse(report.pair(rows, "local", "guard", True)["passed"])
        with self.assertRaises(ValueError):
            report.pair(rows[:-1], "local", "guard")

    def test_openic2_requires_replay(self):
        text = "media 123 focus3 WON turn 311 cities 334 peak 334 every 60 turns [] battles 9/10 faults 0"
        with self.assertRaises(ValueError):
            openic2.parse(text, "media", 123, "baseline")
        r = openic2.parse(
            text
            + "\n    given 540, played again from the record: the same in all 311 turns",
            "media",
            123,
            "baseline",
        )
        self.assertEqual(r["verifiedTurns"], 311)

    def test_crash_is_not_loss(self):
        with self.assertRaises(ValueError):
            openic2.parse(
                "media 123 focus3 stuck turn 3 cities 8", "media", 123, "baseline"
            )

    def test_real_format_gate_and_unverified_result(self):
        import contextlib, io

        stamp = dict(phase="pilot", engine=self.spec["engine"])
        cells = [("media", 123, a) for a in self.spec["arms"]]
        for n, s, a in cells:
            folder = self.root / f"{n}-{s}-{a}"
            folder.mkdir()
            r = dict(
                nation=n,
                seed=s,
                arm=a,
                stamp=stamp,
                source="abc",
                verifiedSteps=0,
                winner=None,
                cities=11,
                ending="time",
                victoryStatus="Expired",
                metrics={},
            )
            (folder / "result.json").write_text(json.dumps(r))
            (folder / "defences.json").write_text("[]")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(report.report(self.root, cells, stamp)["passed"])
        r.update(winner="media", cities=334)
        (folder / "result.json").write_text(json.dumps(r))
        with self.assertRaisesRegex(ValueError, "Unverified"):
            report.report(self.root, cells, stamp)

    def test_compare_rejects_mixed_inputs(self):
        import compare

        spec = Path("experiments/frontier.json")
        a = self.root / "oic.jsonl"
        b = self.root / "other.jsonl"
        stamp = {"engine": self.spec["engine"], "plan": lab.digest(spec)}

        def rows(arms):
            for n, seeds in self.spec["seeds"].items():
                for arm in arms:
                    yield dict(nation=n, seed=seeds[0], arm=arm, round=480, cities=300)

        a.write_text(
            "".join(
                json.dumps(
                    dict(
                        r,
                        stamp=stamp,
                        verifiedSteps=0,
                        winner=None,
                        ending="time",
                        victoryStatus="Expired",
                    )
                )
                + "\n"
                for r in rows(self.spec["arms"])
            )
        )
        b.write_text(
            "".join(
                json.dumps(
                    dict(
                        r,
                        engine=openic2.REV,
                        plan=stamp["plan"],
                        verifiedTurns=0,
                        outcome="time",
                    )
                )
                + "\n"
                for r in rows(openic2.ARMS)
            )
        )
        result = compare.export(spec, a, b, self.root)
        self.assertEqual(len(result), 30)
        self.assertTrue(all(r["near"] for r in result))
        b.write_text(b.read_text().replace(stamp["plan"], "other"))
        with self.assertRaisesRegex(ValueError, "Mismatched"):
            compare.export(spec, a, b, self.root)

    def test_behaviour_can_qualify_on_tied_outcomes(self):
        rows = [
            dict(
                nation="media",
                seed=i,
                arm=a,
                cities=110,
                winner=None,
                ending="time",
                victoryStatus="Expired",
                metrics={},
            )
            for i in range(2)
            for a in ("local", "guard")
        ]
        for confirm in [False, True]:
            verdict = report.pair(rows, "local", "guard", confirm)
            self.assertTrue(verdict["passed"])
            self.assertTrue(verdict["behaviourReviewRequired"])
            self.assertFalse(
                report.pair(rows, "local", "guard", confirm, historical=True)["passed"]
            )
        rows[1]["cities"] += 20
        rows[3]["cities"] -= 19
        verdict = report.pair(rows, "local", "guard", True)
        self.assertLess(verdict["lower"], 0)
        self.assertTrue(verdict["passed"])
        rows[3]["cities"] -= 2
        self.assertEqual(
            report.pair(rows, "local", "guard")["review"], ["lower mean cities"]
        )
        rows[0]["winner"] = "media"
        self.assertIn("fewer wins", report.pair(rows, "local", "guard")["review"])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            report.pair(rows + [rows[0]], "local", "guard")

    def test_named_profiles_and_confirmation(self):
        spec = dict(
            self.spec,
            arms=["basic", "only-ferry", "all"],
            control="basic",
            candidate="only-ferry",
            profiles={
                "basic": {},
                "only-ferry": {"protectFerries": True, "counterWin": 0.44},
                "all": {"protectRecruiters": True, "protectFerries": True},
            },
            openic2=["baseline", "roles"],
        )
        spec.pop("gate")
        path = self.root / "spec"
        path.write_text(json.dumps(spec))
        normalized = lab.profiles(lab.load(path))
        self.assertTrue(normalized["only-ferry"]["protectFerries"])
        self.assertFalse(normalized["only-ferry"]["protectRecruiters"])
        self.assertEqual(normalized["only-ferry"]["counterWin"], 0.44)
        self.assertEqual(
            {a for n, s, a in lab.plan(spec, "confirm")}, {"basic", "only-ferry"}
        )
        for options in (
            {"typo": 1},
            {"counterWin": -0.1},
            {"protectFerries": 1},
            {"siegeRetention": True},
        ):
            spec["profiles"]["basic"] = options
            path.write_text(json.dumps(spec))
            with self.assertRaises(ValueError):
                lab.load(path)
        path.write_text('{"engine":1,"engine":2}')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            lab.load(path)

    def test_shards_cover_each_game_once(self):
        for phase in ["pilot", "confirm"]:
            cells = list(lab.plan(self.spec, phase))
            split = [lab.partition(cells, i, 4) for i in range(4)]
            self.assertCountEqual(sum(split, []), cells)
            with self.assertRaises(ValueError):
                lab.partition(cells, 4, 4)

    def test_ci_selects_reviewed_issue_or_smoke(self):
        from ci_plan import choose

        plan = "experiments/issue-12.json"
        self.assertEqual(choose(["lab.py", plan]), plan)
        self.assertEqual(choose(["adapter/Frontier.cs"]), "experiments/smoke.json")
        self.assertEqual(choose(["README.md", "experiments/other.json"]), "")
        with self.assertRaises(ValueError):
            choose([plan, "experiments/issue-34.json"])
