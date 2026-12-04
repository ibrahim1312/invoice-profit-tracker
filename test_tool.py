import unittest
from pathlib import Path
from tool import report

class ProfitTests(unittest.TestCase):
    def test_monthly_profit(self):
        self.assertEqual(report(Path(__file__).with_name("example.csv"))["2026-12"],{"income":"100","expenses":"25","profit":"75"})
