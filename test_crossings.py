from unittest import TestCase
from crossings import episodes


class Study(TestCase):
    def test_denominator(self):
        starts = [(3, army, "start", 1, 2, 4, 5, "goal", 10) for army in "abcd"]
        records, m = episodes(starts + [(5, "a", "wait", "repair"), (23, "a", "landed"),
                                       (24, "b", "landed"), (5, "c", "abandoned")])
        self.assertEqual((4, 1, 1, 1, 83, 1), tuple(m[k] for k in
            ("opportunities", "onTime", "unfinished", "abandoned", "capped", "wait-repair")))
        self.assertEqual("unfinished", records[-1]["outcome"])

    def test_no_double_count(self):
        with self.assertRaises(ValueError):
            episodes([(1, "a", "start", 1, 2, 4, 5, "goal", 0)] * 2)
