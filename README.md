# Day 57: Scheduling Scripts

Part of the 84-Day Python & Advanced Excel Mastery Roadmap — Phase 4: Excel + Python Integration (Days 51-65).

## Overview
Automates the execution of a Python script using Windows Task Scheduler (or cron on Mac/Linux), removing the need to manually trigger it each day.

## What It Does
`daily_portfolio_logger.py` logs a timestamped snapshot of sample NSE stock prices (RELIANCE, TCS, INFY, HDFC, WIPRO) to `portfolio_log.xlsx`. Each scheduled run appends a new set of rows without overwriting previous entries.

## Tech Used
- `openpyxl` — read/write Excel files
- `datetime` — timestamping each run
- `os` — checking file existence
- Windows Task Scheduler / cron — external scheduling, no new library required

## How to Schedule

### Windows
1. Wrap the script in a batch file:
   ```
   @echo off
   cd /d "C:\path\to\this\folder"
   python daily_portfolio_logger.py
   ```
2. Open Task Scheduler → Create Basic Task.
3. Set a daily trigger and a start time.
4. Set the action to run the `.bat` file, with "Start in" pointing to this folder.

### Mac/Linux (cron)
1. Run `crontab -e`.
2. Add a line such as:
   ```
   0 9 * * * /usr/bin/python3 /path/to/daily_portfolio_logger.py >> /path/to/cron_log.txt 2>&1
   ```
3. Save, then confirm with `crontab -l`.

## Files
- `daily_portfolio_logger.py` — main script
- `portfolio_log.xlsx` — generated automatically on first run

## Roadmap Context
Builds toward the Day 78 capstone Financial Dashboard project, where scheduled data updates will feed the live dashboard.
