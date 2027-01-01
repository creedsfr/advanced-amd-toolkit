"""Static release hygiene only; Pine compilation requires TradingView."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SourceTests(unittest.TestCase):
    def setUp(self):
        self.lite = (ROOT / "pine/amd_lite.pine").read_text(encoding="utf-8")
        self.full = (ROOT / "pine/advanced_amd_v1_2.pine").read_text(encoding="utf-8")

    def test_license_headers(self):
        self.assertIn("Mozilla Public License", self.lite)
        self.assertIn("Mozilla Public License", self.full)
        self.assertIn("© tradeforopp", self.full)
        self.assertIn("Mozilla Public License Version 2.0", (ROOT / "LICENSE").read_text())

    def test_pine_versions_and_declarations(self):
        for source in (self.lite, self.full):
            self.assertEqual(len(re.findall(r"^//@version=6$", source, re.M)), 1)
            self.assertEqual(len(re.findall(r"^indicator\(", source, re.M)), 1)

    def test_lite_no_lookahead_on(self):
        self.assertNotIn("barmerge.lookahead_on", self.lite)
        self.assertIn("barmerge.lookahead_off", self.lite)
        self.assertIn("barmerge.gaps_on", self.lite)

    def test_lite_uses_close_confirmation(self):
        self.assertIn("barstate.isconfirmed", self.lite)
        self.assertIn("peerOpenTime == time", self.lite)
        self.assertIn("peerCloseTime == time_close", self.lite)
        self.assertEqual(self.lite.count("alertcondition("), 6)

    def test_lite_no_strategy_orders(self):
        self.assertNotRegex(self.lite, r"\bstrategy\.(entry|exit|order|close)\(")

if __name__ == "__main__":
    unittest.main()
