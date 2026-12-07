"""
Build a backup file full of made-up sample data, for screenshots and demos.

It uses the app's own data layer, so the result is a normal EasyBudget backup
that Settings -> Import data accepts. No real finances are involved: every
name and amount below is invented.

Run from the android/ folder:

    python tools/sample_backup.py                      # dates around today
    python tools/sample_backup.py --today 2026-12-07 --out sample.json
"""

import argparse
import os
import sys
import tempfile
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from easybudget import database as db  # noqa: E402
from easybudget.formatting import backup_json  # noqa: E402


def _weekday_on_or_after(d: date, weekday: int) -> date:
    """First date on or after d that falls on weekday (Monday = 0)."""
    return d + timedelta(days=(weekday - d.weekday()) % 7)


def _money(dollars: float) -> int:
    return int(round(dollars * 100))


def build(today: date) -> dict:
    """Return backup data with three sample profiles, centred on today's month."""
    month_start = today.replace(day=1)
    prev_month = (month_start - timedelta(days=1)).replace(day=1)
    horizon = (month_start + timedelta(days=95)).replace(day=1) - timedelta(days=1)
    until = horizon.isoformat()

    def on(day: int, base: date = month_start) -> str:
        return base.replace(day=day).isoformat()

    with tempfile.TemporaryDirectory() as tmp:
        db.init(os.path.join(tmp, "sample.db"))
        try:
            personal = db.current_account()           # the default "Personal" profile

            # Personal: a paycheck every two weeks and the usual monthly bills.
            db.insert_txn(on(1, prev_month), _money(1150.00), "Starting balance")
            payday = _weekday_on_or_after(prev_month, 4)          # first Friday
            db.create_rule(payday.isoformat(), _money(980.00), "Paycheck", 2, "week", until)
            db.create_rule(on(1, prev_month), -_money(1150.00), "Rent", 1, "month", until)
            db.create_rule(on(5, prev_month), -_money(29.99), "Gym membership", 1, "month", until)
            db.create_rule(on(12, prev_month), -_money(45.00), "Phone bill", 1, "month", until)
            db.create_rule(on(18, prev_month), -_money(60.00), "Internet", 1, "month", until)
            db.create_rule(on(22, prev_month), -_money(15.49), "Streaming", 1, "month", until)
            db.create_rule(on(26, prev_month), -_money(132.50), "Car insurance", 1, "month", until)
            saturday = _weekday_on_or_after(prev_month, 5)
            db.create_rule(saturday.isoformat(), -_money(85.00), "Groceries", 1, "week", until)
            db.create_rule(on(15, prev_month), -_money(240.00), "Car payment", 1, "month", until)

            # A few one-off entries this month.
            for day, dollars, note in (
                (3, -4.75, "Coffee"),
                (6, -48.20, "Gas"),
                (9, -23.10, "Pharmacy"),
                (10, 120.00, "Sold old bike"),
                (14, -62.80, "Dinner out"),
                (17, -40.00, "Birthday gift"),
                (20, -310.00, "Car repair"),
                (24, -54.30, "Gas"),
            ):
                db.insert_txn(on(day), _money(dollars), note)

            # Side gig: freelance income and a software subscription.
            side = db.create_account("Side gig")
            db.set_current_account(side)
            db.insert_txn(on(1, prev_month), _money(300.00), "Starting balance")
            db.create_rule(on(8, prev_month), _money(450.00), "Client invoice", 1, "month", until)
            db.create_rule(on(2, prev_month), -_money(12.00), "Design software", 1, "month", until)
            db.insert_txn(on(11), -_money(36.00), "Printer ink")

            # Savings: a transfer in every other week.
            savings = db.create_account("Savings")
            db.set_current_account(savings)
            db.insert_txn(on(1, prev_month), _money(2400.00), "Starting balance")
            db.create_rule(payday.isoformat(), _money(200.00), "Transfer in",
                           2, "week", until)

            db.set_current_account(personal)
            for key, value in (("currency", "$"), ("low_balance_cents", "50000"),
                               ("week_start", "sunday"), ("theme", "light")):
                db.set_setting(key, value)
            return db.export_data()
        finally:
            db.close()


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    parser.add_argument("--today", type=date.fromisoformat, default=date.today(),
                        help="date the sample data is centred on (YYYY-MM-DD)")
    parser.add_argument("--out", default="EasyBudget-sample-backup.json",
                        help="where to write the backup file")
    args = parser.parse_args(argv)
    data = build(args.today)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(backup_json(data))
    print(f"Wrote {args.out}: {db.describe_backup(data)}")


if __name__ == "__main__":
    main()
