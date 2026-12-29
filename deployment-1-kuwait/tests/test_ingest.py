import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ingest import load_rows, site_readiness, SITE_INDICATORS

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "infrastructure_kwt_sample.csv")


class TestIngest(unittest.TestCase):
    def test_load_rows(self):
        rows = load_rows(DATA)
        self.assertGreater(len(rows), 100)
        self.assertTrue(all(r["country"] == "Kuwait" for r in rows))
        self.assertTrue(all(r["value"] is None or isinstance(r["value"], float) for r in rows))

    def test_site_indicators_present(self):
        rows = load_rows(DATA)
        codes = {r["code"] for r in rows}
        for code in SITE_INDICATORS.values():
            self.assertIn(code, codes, msg=code)

    def test_site_readiness(self):
        rows = load_rows(DATA)
        rr = site_readiness(rows)
        self.assertGreater(len(rr), 0)
        for r in rr:
            self.assertGreaterEqual(r["score"], 0)
            self.assertLessEqual(r["score"], r["total"])
            self.assertEqual(r["total"], len(SITE_INDICATORS))

    def test_latest_year_has_data(self):
        rows = load_rows(DATA)
        rr = site_readiness(rows)
        last = rr[-1]
        self.assertGreater(last["score"], 0)


if __name__ == "__main__":
    unittest.main()
