"""Tests for tools/sample_backup.py, the made-up data used for screenshots."""

import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date

ANDROID = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ANDROID)
sys.path.insert(0, os.path.join(ANDROID, "tools"))

import sample_backup  # noqa: E402
from easybudget import database as db  # noqa: E402

TODAY = date(2026, 12, 7)


class TestSampleBackup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = sample_backup.build(TODAY)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        db.init(os.path.join(self.tmp.name, "import.db"))

    def tearDown(self):
        db.close()
        self.tmp.cleanup()

    def test_is_a_valid_backup(self):
        db.validate_backup(self.data)          # raises if the app would reject it

    def test_imports_three_profiles(self):
        db.import_data(self.data)
        self.assertEqual([a["name"] for a in db.list_accounts()],
                         ["Personal", "Side gig", "Savings"])
        self.assertEqual(db.get_account(db.current_account())["name"], "Personal")

    def test_has_recurring_entries_in_every_profile(self):
        profiles = {r["account_id"] for r in self.data["recurring_rules"]}
        self.assertEqual(profiles, {a["id"] for a in self.data["accounts"]})
        units = {(r["every_n"], r["unit"]) for r in self.data["recurring_rules"]}
        self.assertIn((2, "week"), units)
        self.assertIn((1, "month"), units)

    def test_month_shows_every_balance_color(self):
        """The screenshot month has negative, below-warning and healthy days."""
        db.import_data(self.data)
        warning = int(self.data["settings"]["low_balance_cents"])
        balances = db.daily_balances("2026-12-01", "2026-12-31").values()
        self.assertTrue(any(c < 0 for c in balances))
        self.assertTrue(any(0 <= c < warning for c in balances))
        self.assertTrue(any(c >= warning for c in balances))

    def test_is_repeatable(self):
        again = sample_backup.build(TODAY)
        for key in ("settings", "accounts", "recurring_rules", "transactions"):
            self.assertEqual(again[key], self.data[key])

    def test_command_line_writes_a_file(self):
        out = os.path.join(self.tmp.name, "sample.json")
        with redirect_stdout(io.StringIO()):
            sample_backup.main(["--today", TODAY.isoformat(), "--out", out])
        with open(out, encoding="utf-8") as f:
            self.assertIn('"app"', f.read())


if __name__ == "__main__":
    unittest.main()
