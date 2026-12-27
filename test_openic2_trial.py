import json, tempfile, unittest
from pathlib import Path
import openic2_trial as t

PLAN = Path("experiments/openic2/rescue.json")
WON = "rome 5 focus3 WON turn 300 cities 334 peak 334 every 60 turns [9 20] battles 8/9 faults 0 lost clicks 0/9 1 s | You have conquered the Mediterranean, a unique achievement.\n"
AGAIN = "    given 5 orders, played again from the record: the same in all 300 turns\n"


def game(seed, arm, outcome="time", cities=100, destroyed=2):
    return dict(zip(t.COLUMNS, ("rome", seed, arm, outcome, "", 480, cities, destroyed, 0, 0, 0, 0)))


class OpenIC2Tests(unittest.TestCase):
    def test_every_plan_loads(self):
        for path in Path("experiments/openic2").glob("*.json"):
            self.assertTrue(t.cells(t.load(path)))

    def test_plan_cannot_change_what_the_runner_fixes(self):
        spec = json.loads(PLAN.read_text())
        spec["arms"]["join"]["options"] = ["--sight", "exact"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text(json.dumps(spec))
            with self.assertRaises(ValueError):
                t.load(path)

    def test_a_win_must_replay(self):
        with self.assertRaises(ValueError):
            t.parse(("rome", 5, "a"), WON, "")
        row = t.parse(("rome", 5, "a"), WON + AGAIN, "turn 3:\n  lost: s1 5000 to 0 men (x)\n  lost: s2 5000 to 40 men (x)\n")
        self.assertEqual((row["outcome"], row["destroyed"], row["destroyedMen"], row["replayedTurns"]), ("WON", 1, 5000, 300))

    def test_reason_of_a_lost_seat(self):
        text = "rome 5 focus3 lost turn 60 cities 9 peak 17 every 60 turns [10] battles 0/2 faults 0 lost clicks 0/126 2 s | Your army have deposed you because they have not been paid."
        self.assertEqual(t.parse(("rome", 5, "a"), text, "")["lostBy"], "unpaid")

    def test_campaign_check(self):
        rows = [game(s, a) for s in range(1, 7) for a in ("old", "new")]
        self.assertEqual(t.compare(rows, "old", "new")["verdict"], "held")
        rows[-1]["cities"] = 99
        self.assertEqual(t.compare(rows, "old", "new")["verdict"], "review")
        rows[-1].update(cities=300, outcome="stuck")
        self.assertEqual(t.compare(rows, "old", "new")["verdict"], "blocked")
        with self.assertRaises(ValueError):
            t.compare(rows[:-1], "old", "new")

    def test_statistics(self):
        self.assertAlmostEqual(t.quantile(59), 2.662, 2)
        self.assertAlmostEqual(t.sign(8, 0), 0.0078125)
        self.assertEqual(t.sign(3, 3), 1)


if __name__ == "__main__":
    unittest.main()
