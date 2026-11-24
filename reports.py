"""
reports.py - sales reports logic (Courtney).

Reads the recorded sales and builds a daily report as plain text,
which gui.py displays in a text box.

Functions in this file:
    resolve_report_date(typed) - check the typed date (blank = today)
    build_report(report_date)  - build the report text for that date
"""

from datetime import datetime, date

import storage


def resolve_report_date(typed):
    """Turn the typed date into YYYY-MM-DD. Blank means today.
    Raises ValueError if the date is not in the right format."""
    typed = typed.strip()
    if typed == "":
        return date.today().strftime("%Y-%m-%d")
    try:
        # strptime reads text as a date in this EXACT format. Text like
        # 12/01/2026 or 2026-13-45 fails with ValueError.
        return datetime.strptime(typed, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        # Replace Python's message with one the user will understand.
        raise ValueError("Please enter the date as YYYY-MM-DD, "
                         "e.g. 2026-12-01, or leave it blank for today.")


def build_report(report_date):
    """Build the sales report for one date and return it as a string."""
    sales = storage.load_sales()

    # List comprehension: a one-line loop that keeps only this date's sales.
    matching = [sale for sale in sales if sale["date"] == report_date]

    text = f"SALES REPORT FOR {report_date}\n"
    text += "=" * 48 + "\n\n"  # "=" repeated 48 times = a divider line

    # Checking for zero sales here also stops a divide-by-zero below.
    if len(matching) == 0:
        text += "No sales recorded on this date.\n"
    else:
        total_revenue = 0.0
        # enumerate(..., start=1) numbers the sales 1, 2, 3 (not 0, 1, 2).
        for number, sale in enumerate(matching, start=1):
            # Values read from a CSV are always text, so convert with float().
            total_revenue += float(sale["total"])
            text += (f"{number}. {sale['time']}  by {sale['cashier']}\n"
                     f"   {sale['items']}\n"
                     f"   Total: ${float(sale['total']):.2f}   "
                     f"Paid: ${float(sale['paid']):.2f}   "
                     f"Change: ${float(sale['change']):.2f}\n\n")
        text += "=" * 48 + "\n"
        text += f"Number of sales: {len(matching)}\n"
        text += f"Total revenue:   ${total_revenue:.2f}\n"
        text += f"Average sale:    ${total_revenue / len(matching):.2f}\n"
    return text
