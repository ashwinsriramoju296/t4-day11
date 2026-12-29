import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "helsinki_buildings_sample.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "helsinki-digital-twin")
        self.assertEqual(s["rows"], 30)
        self.assertGreater(s["total_floor_area_m2"], 0)


if __name__ == "__main__":
    unittest.main()
