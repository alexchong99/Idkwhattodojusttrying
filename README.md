# Idkwhattodojusttrying

This repository contains a ready-to-use long-horizon DCA tracker for **QQQM**.

## What is included

- `spreadsheet/QQQM_DCA_Tracker.csv` — 50-year monthly DCA schedule (600 rows) with formulas for:
  - planned trade dates,
  - fee-adjusted net invested amount,
  - MYR conversion tracking,
  - status (`UPCOMING`, `DUE NOW`, `OVERDUE`, `DONE`),
  - cumulative investment/shares,
  - average cost and unrealized P/L,
  - simple 8% annual projection.
- `reminders/qqqm_monthly_reminder.ics` — recurring monthly reminder calendar file.
- `spreadsheet/PROCESS_CHECKLIST.md` — monthly execution checklist.
- `spreadsheet/META_PROMPT.md` — accountability prompt for AI check-ins.
- `tools/build_dca_tracker.py` — script that regenerates the CSV schedule.

## Quick start

1. Open `spreadsheet/QQQM_DCA_Tracker.csv` in Google Sheets or Excel.
2. Keep config defaults, or edit only the value cells in rows 2–8.
3. Each month, fill columns:
   - `F` (`USD/MYR Used`),
   - `J` (`Actual Gross USD`),
   - `M` (`Actual Shares`),
   - `N` (`Actual QQQM Price`),
   - `I` (`Actual Trade Date`) and notes.
4. Import `reminders/qqqm_monthly_reminder.ics` into your calendar.
5. Follow `spreadsheet/PROCESS_CHECKLIST.md` strictly.

## Regenerate tracker

```bash
python tools/build_dca_tracker.py
```
