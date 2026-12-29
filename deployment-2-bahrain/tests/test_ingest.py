import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ingest import load_rows, by_governorate, by_subtype, missing_coords

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "restaurants_cafes_sample.csv")


class TestIngest(unittest.TestCase):
    def test_load_rows(self):
        rows = load_rows(DATA)
        self.assertGreater(len(rows), 5)
        self.assertTrue(all(r["type"] == "RESTAURANTS" for r in rows))

    def test_governorates(self):
        rows = load_rows(DATA)
        d = by_governorate(rows)
        self.assertIn("CAPITAL", d)
        self.assertGreater(d["CAPITAL"], 0)

    def test_subtypes(self):
        rows = load_rows(DATA)
        d = by_subtype(rows)
        self.assertGreater(len(d), 5)

    def test_coords_present(self):
        rows = load_rows(DATA)
        mc = missing_coords(rows)
        self.assertLess(len(mc), len(rows) * 0.05)


if __name__ == "__main__":
    unittest.main()
