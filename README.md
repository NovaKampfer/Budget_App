# EasyBudget

A simple, **offline**, **ad-free** personal budget tracker. See your balance
for every day on a calendar, and plan ahead with recurring income and expenses.

This repository contains two separate apps:

| Folder | App | Built with |
| --- | --- | --- |
| [`android/`](android) | **Android phone app** (v1.2.0) – redesigned UI with light & dark mode | Python · Kivy · KivyMD · Buildozer |
| [`windows/`](windows) | **Windows desktop app** – the original version | Python · Kivy · KivyMD |

Both apps store everything locally in SQLite. Nothing is sent anywhere.

## Screenshots

Android app, with made-up sample data (see [`android/tools/sample_backup.py`](android/tools/sample_backup.py)).

<table>
  <tr>
    <td align="center" width="25%"><img src="docs/screenshots/01_calendar.png" width="200" alt="Calendar with each day's ending balance in green, orange or red"><br><sub>Every day's ending balance, colored green, orange or red</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/02_calendar_dark.png" width="200" alt="The same calendar in dark mode"><br><sub>Dark mode, one tap from the moon button</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/03_add_expense.png" width="200" alt="New expense screen with amount keypad, description and date"><br><sub>Add an expense or income with the built-in keypad</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/04_recurring.png" width="200" alt="New recurring expense set to repeat every 2 weeks"><br><sub>Recurring entries: bills, paychecks, subscriptions</sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><img src="docs/screenshots/05_repeat_options.png" width="200" alt="Repeat options from every day to every year"><br><sub>Repeat every day, week, 2–4 weeks, month, 2/3/6 months or year</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/06_edit_series.png" width="200" alt="Edit or delete one occurrence, this and future, or all"><br><sub>Change one occurrence, this and future ones, or the whole series</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/07_profiles.png" width="200" alt="Profiles sheet with Personal, Side gig and Savings"><br><sub>Separate profiles, each with its own balance</sub></td>
    <td align="center" width="25%"><img src="docs/screenshots/08_settings.png" width="200" alt="Settings: theme, currency, low balance warning, week start, backup"><br><sub>Settings, plus export and import of a backup file</sub></td>
  </tr>
</table>

## Features (Android app)

- **Calendar of balances** – every day shows its ending balance: green, orange
  when it drops below your low-balance warning, red when it goes negative.
  Swipe or use the arrows to change month.
- **Balance card** – the selected day's balance and this month's income and
  expenses, with a warning when you're below your threshold.
- **Expenses and income** – one-off or recurring (every day, week, 2/3/4 weeks,
  month, 2/3/6 months or year), entered with a big on-screen keypad.
- **Edit or delete** a single occurrence, *this and all future* occurrences, or
  the whole series.
- **Profiles** – separate budgets (e.g. Personal, Side gig, Savings), each with
  its own transactions and balance.
- **Adjust current balance** to match your real bank account.
- **Light and dark theme** – follow the phone, or pick one.
- **Settings** – currency symbol, low-balance warning, first day of the week.
- **Backup and restore** – export everything to a file (Downloads, Google
  Drive…) and import it again, using Android's own file picker.
- **Private** – no ads, no tracking, no account and no internet permission.

The Windows app has the calendar, one-off and recurring transactions, and
edit/delete of single occurrences or whole series. See
[windows/README.md](windows/README.md).

## What's new

**December 2026**
- Confirm sheets show their whole message. Before, the second sentence was cut
  off with "…", hiding warnings like "This can't be undone." and "Everything
  currently in the app is replaced."
- Restoring a backup names the file you picked instead of showing a raw path
  like `raw:/storage/emulated/0/…`.
- APK builds work again: GitHub Actions now installs a stable Android
  build-tools version first, because Buildozer can't install the new
  38.0.0-rc1 pre-release and the build stopped with "Aidl not found".
- Screenshots of the Android app (above).
- The unit tests now run with a plain `python -m unittest` from `android/`
  (before, that command found no tests).
- `android/tools/sample_backup.py` builds a backup full of made-up data for
  demos and screenshots, with 6 new tests that check it always imports cleanly.

**November 2026 – Android app 1.2.0**
- New Android app in `android/`, redesigned with light and dark mode; the
  original desktop app moved to `windows/`.
- Profiles: keep separate budgets side by side.
- Backup and restore through Android's file picker.
- Smooth calendar swiping and instant month changes.
- Fixed a crash when reopening the app.
- Every APK built by GitHub Actions is signed with the same key, so a new
  version installs over the old one and keeps your data.

## Build and run

**Android APK (no setup):** every push to `android/` runs the *Android APK*
workflow. Open the latest run in the **Actions** tab, download the
**EasyBudget-apk** artifact, unzip it and install the `.apk` on your phone.

**Android APK on your own machine** (Linux, macOS, or WSL2 on Windows):

```bash
pip install --user --upgrade buildozer
cd android
buildozer android debug            # APK ends up in android/bin/
```

The full list of system packages is in [android/README.md](android/README.md).

**Android app on a computer** (phone-sized window, handy for development):

```bash
cd android
python -m venv .venv
.venv/bin/pip install -r requirements-desktop.txt    # Windows: .venv\Scripts\pip ...
.venv/bin/python main.py
```

**Windows app:** double-click `windows/run.bat`. The first run creates a virtual
environment and installs Kivy and KivyMD.

## Tests

41 unit tests cover the Android app's data layer (balances, recurring rules,
profiles, backup/restore), money and file-name formatting, and the sample data. They need only
Python 3.9+, not Kivy:

```bash
cd android
python -m unittest -v
```
