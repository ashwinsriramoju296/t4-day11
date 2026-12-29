import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "restaurants_cafes_sample.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "bahrain-restaurant-ops")
        self.assertGreater(s["rows"], 5)
        self.assertIn("CAPITAL", s["by_governorate"])


if __name__ == "__main__":
    unittest.main()
