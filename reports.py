
"""
ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
reports.py

Handles sales reports and revenue calculations.
"""

import csv
import os
from datetime import datetime, date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SALES_FILE = os.path.join(BASE_DIR, "sales.csv")


def load_sales():
    """Load sales records from sales.csv."""

    if not os.path.exists(SALES_FILE):
        return []

    with open(SALES_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def get_total_revenue(sales):
    """Calculate total revenue from sales records."""

    total = 0

    for sale in sales:
        try:
            total += float(sale.get("total", 0) or 0)
        except (ValueError, TypeError):
            continue

    return total


def get_daily_sales(sales, report_date=None):
    """Return sales made on a particular date."""

    if report_date is None:
        report_date = date.today().strftime("%Y-%m-%d")

    daily_sales = []

    for sale in sales:
        if sale.get("date") == report_date:
            daily_sales.append(sale)

    return daily_sales


def display_sales_report():
    """Display the complete sales report."""

    sales = load_sales()

    print("\n========== ANTEIKU SALES REPORT ==========")

    if not sales:
        print("No sales records available.")
        return

    revenue = get_total_revenue(sales)
    transactions = len(sales)
    average = revenue / transactions

    print("Total Transactions:", transactions)
    print(f"Total Revenue: ${revenue:.2f}")
    print(f"Average Sale: ${average:.2f}")

    print("\n========== SALES RECORDS ==========")

    for sale in sales:
        print("----------------------------------")
        print("Date:", sale.get("date", "N/A"))
        print("Time:", sale.get("time", "N/A"))
        print("Cashier:", sale.get("cashier", "N/A"))
        print("Items:", sale.get("items", "N/A"))
        print("Total: $", sale.get("total", "0"))
        print("Amount Paid: $", sale.get("paid", "0"))
        print("Change: $", sale.get("change", "0"))


def display_daily_report():
    """Display sales for a selected date."""

    sales = load_sales()

    report_date = input(
        "Enter date (YYYY-MM-DD), or press Enter for today: "
    ).strip()

    if not report_date:
        report_date = date.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(report_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return

    daily_sales = get_daily_sales(sales, report_date)

    print("\n========== DAILY SALES REPORT ==========")
    print("Report Date:", report_date)

    if not daily_sales:
        print("No sales recorded for this date.")
        return

    revenue = get_total_revenue(daily_sales)

    print("Number of Transactions:", len(daily_sales))
    print(f"Total Revenue: ${revenue:.2f}")
    print(f"Average Sale: ${revenue / len(daily_sales):.2f}")


def manage_reports():
    """Display the reports menu."""

    while True:
        print("\n========== MANAGE REPORTS ==========")
        print("1. View All Sales")
        print("2. View Daily Sales")
        print("3. View Total Revenue")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_sales_report()

        elif choice == "2":
            display_daily_report()

        elif choice == "3":
            sales = load_sales()
            revenue = get_total_revenue(sales)
            print(f"\nTotal Revenue: ${revenue:.2f}")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")
