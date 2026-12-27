"""Public CI can audit OpenIC2 result grids without loading the game file."""
import csv
from collections import Counter
from pathlib import Path
import tempfile
import unittest

import openic2_trial as trial
from lab import digest


class ArchiveTests(unittest.TestCase):
    def test_openic2_grids(self):
        for path in Path("experiments/openic2").glob("*.json"):
            spec = trial.load(path)
            archive = Path("results/openic2") / path.stem
            if not (archive / "results.tsv").exists():
                continue
            with self.subTest(path=path):
                with (archive / "results.tsv").open(newline="") as f:
                    rows = list(csv.DictReader(f, delimiter="\t"))
                for row in rows:
                    for col in trial.COLUMNS:
                        if col not in ("nation", "arm", "outcome", "lostBy"):
                            row[col] = int(row[col])
                    self.assertTrue(0 <= row["cities"] <= 334)
                    if row["outcome"] == "WON" and spec.get("replay", True):
                        self.assertGreater(row["replayedTurns"], 0)
                self.assertEqual(
                    Counter((r["nation"], r["seed"], r["arm"]) for r in rows),
                    Counter(trial.cells(spec)),
                )
                with tempfile.TemporaryDirectory() as tmp:
                    trial.report(spec, path.stem, digest(path), rows, Path(tmp))
                    self.assertEqual((archive / "README.md").read_text(),
                                     (Path(tmp) / "README.md").read_text())
