import openpyxl
from openpyxl import Workbook, load_workbook
import datetime
import os

LOG_FILE = "portfolio_log.xlsx"

# Sample portfolio snapshot — replace with live data once you reach
# Phase 4's API days (Day 60-62)
portfolio_data = {
    "RELIANCE": 2890.50,
    "TCS": 3845.20,
    "INFY": 1654.75,
    "HDFC": 1689.30,
    "WIPRO": 412.60
}


def log_portfolio_snapshot():
    # Create the log file with headers if it doesn't exist yet
    if not os.path.exists(LOG_FILE):
        wb = Workbook()
        ws = wb.active
        ws.title = "Daily Log"
        ws.append(["Timestamp", "Stock", "Price (INR)"])
        wb.save(LOG_FILE)

    # Load existing workbook and append today's snapshot
    wb = load_workbook(LOG_FILE)
    ws = wb["Daily Log"]

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for stock, price in portfolio_data.items():
        ws.append([timestamp, stock, price])

    wb.save(LOG_FILE)
    print(f"Portfolio snapshot logged at {timestamp}")


if __name__ == "__main__":
    log_portfolio_snapshot()
