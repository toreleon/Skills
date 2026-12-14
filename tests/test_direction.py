import json
from pathlib import Path
import runpy
import unittest

root = Path(__file__).resolve().parents[1] / "skills/film-direction"
audit = runpy.run_path(str(root / "scripts/check_take.py"))["audit"]


class Direction(unittest.TestCase):
    def setUp(self):
        self.take = json.loads((root / "references/take.json").read_text())

    def test_travel(self):
        self.assertIn("27.00 px", audit(self.take))

    def test_reject(self):
        for key, bad in [
            ("shots", [[0, 5], [7, 12]]), ("shots", [[0, 6], [7, 12]]),
            ("travel", -22), ("travel", 30), ("impact", 6),
            ("samples", self.take["samples"][1:]), ("sound", [8, 8]),
            ("sound", [11]), ("sound", []), ("tolerance", -1)
        ]:
            with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                audit({**self.take, key: bad})

    def test_both_sockets(self):
        for column in (2, 3):
            for bad in (2.1, float("nan"), -1):
                self.take["samples"][2][column] = bad
                with self.assertRaises(ValueError):
                    audit(self.take)
            self.take["samples"][2][column] = 0
