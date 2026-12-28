from pathlib import Path
import unittest
import lab
from guard_effects import effects, tables


class GuardTests(unittest.TestCase):
    def test_grid(self):
        spec = lab.load(Path("experiments/issue-6.json"))
        cells = list(lab.plan(spec, "fixed"))
        self.assertEqual(len(set(cells)), 1920)
        self.assertEqual(len(cells), 1920)
        for name in ("frontier", "guard-large", "issue-4", "replay-check", "smoke"):
            prior = lab.load(Path(f"experiments/{name}.json"))
            self.assertTrue(
                set(sum(prior["seeds"].values(), [])).isdisjoint(s for _, s, _ in cells)
            )
        shards = [lab.partition(cells, i, 16) for i in range(16)]
        self.assertTrue(all(len(x) == 120 for x in shards))
        self.assertCountEqual(sum(shards, []), cells)

    def test_contrasts(self):
        spec = lab.load(Path("experiments/issue-6.json"))
        rows = []
        for n, s, a in list(lab.plan(spec, "fixed"))[:16]:
            p = spec["profiles"][a]
            rows.append(
                dict(
                    nation=n,
                    seed=s,
                    arm=a,
                    policy=p,
                    round=100,
                    cities=42,
                    winner=None,
                    ending="time",
                    metrics=dict(
                        caught=3 - int(p["protectFerries"]),
                        lostAttacking=1,
                        cities100=30,
                        cities200=42,
                    ),
                )
            )
        results = dict(effects(rows))
        self.assertEqual(len(results), 7)
        self.assertEqual(results["protectFerries"][0], (-1, 0))
        self.assertEqual(results["protectRecruiters × protectFerries"][0], (0, 0))
        self.assertIn("| guard | 6 | 3.000 |", "\n".join(tables(rows, spec["arms"])))
        with self.assertRaises(ValueError):
            list(effects(rows[:-1]))
