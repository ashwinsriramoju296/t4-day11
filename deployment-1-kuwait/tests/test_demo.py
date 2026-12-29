import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "infrastructure_kwt_sample.csv")


class TestDemo(unittest.TestCase):
    def test_summary(self):
        s = build_summary(DATA)
        self.assertEqual(s["deployment"], "kuwait-site-engineering")
        self.assertGreater(s["rows"], 100)
        self.assertGreater(len(s["readiness"]), 0)


if __name__ == "__main__":
    unittest.main()
