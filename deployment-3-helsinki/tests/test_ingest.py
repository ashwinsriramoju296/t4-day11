import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ingest import load_rows, by_use, by_decade, total_floor_area, missing_energy

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "helsinki_buildings_sample.csv")


class TestIngest(unittest.TestCase):
    def test_load_rows(self):
        rows = load_rows(DATA)
        self.assertEqual(len(rows), 30)
        self.assertTrue(all(r["id"] != "" for r in rows))

    def test_by_use(self):
        rows = load_rows(DATA)
        d = by_use(rows)
        self.assertGreater(len(d), 3)

    def test_by_decade(self):
        rows = load_rows(DATA)
        d = by_decade(rows)
        self.assertGreater(len(d), 3)

    def test_floor_area(self):
        rows = load_rows(DATA)
        a = total_floor_area(rows)
        self.assertGreater(a, 0)

    def test_missing_energy_not_all(self):
        rows = load_rows(DATA)
        me = missing_energy(rows)
        self.assertLess(len(me), len(rows))


if __name__ == "__main__":
    unittest.main()
