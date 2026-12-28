import unittest
from pathlib import Path

import lab


class ReplacementTrial(unittest.TestCase):
    def test_development_and_reserve(self):
        spec = lab.load(Path("experiments/issue-11.json"))
        pilot = list(lab.plan(spec, "pilot"))
        reserve = list(lab.plan(spec, "confirm"))
        self.assertEqual(len(set(pilot)), 1232)
        self.assertEqual(len(set(reserve)), 440)
        self.assertFalse({s for n, s, a in pilot} & {s for n, s, a in reserve})
        self.assertEqual({a for n, s, a in reserve}, {"current", "light8"})
        policies = lab.profiles(spec)
        self.assertEqual({p.pop("fourthArcher") for p in policies.values()},
                         {0, -1, 6000, 8000, 10000, 12000, 15000})
        for profile in policies.values():
            self.assertEqual(profile, policies["current"])
            for key in ("protectRecruiters", "protectFerries", "siegeProjection", "localPayments", "observeRecruitment"):
                self.assertTrue(profile[key])
        for bad in (True, 4000, 6001, 16000):
            spec["profiles"]["light8"]["fourthArcher"] = bad
            with self.assertRaises(ValueError):
                lab.profiles(spec)
