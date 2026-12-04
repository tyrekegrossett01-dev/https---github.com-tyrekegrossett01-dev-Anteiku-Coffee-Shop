
"""
ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
reports.py

Handles sales reports and revenue calculations.
"""

from datetime import datetime, date

from data_store import load_data

SALES_FILE = "sales.csv"


def load_sales():
    """Load sales records from sales.csv (empty list if no sales yet)."""

    return load_data(SALES_FILE)


def to_number(value):
    """Turn a CSV value into a number, using 0 if it is blank or invalid."""

    try:
        return float(value or 0)
    except (ValueError, TypeError):
        return 0.0


def format_sale(sale):
    """Return one sales record as text (columns written by pay_order)."""

    return (
        "----------------------------------\n"
        f"Order Number: {sale.get('order_id', 'N/A')}\n"
        f"Date: {sale.get('date', 'N/A')}   Time: {sale.get('time', 'N/A')}\n"
        f"Cashier: {sale.get('cashier', 'N/A')}\n"
        f"Item: {sale.get('quantity', '0')} x "
        f"{sale.get('product_name', 'N/A')}\n"
        f"Total: ${to_number(sale.get('total')):.2f}\n"
        f"Amount Paid: ${to_number(sale.get('amount_paid')):.2f}\n"
        f"Change: ${to_number(sale.get('change')):.2f}"
    )


def print_sale(sale):
    """Display one sales record."""

    print(format_sale(sale))


def build_report_text(sales, title):
    """Return a whole report (summary + every sale) as text.

    Used by the Sales Reports window in gui.py.
    """

    text = f"{title}\n" + "=" * 42 + "\n"

    # Checking for no sales here also stops a divide-by-zero below.
    if not sales:
        return text + "No sales recorded.\n"

    revenue = get_total_revenue(sales)

    text += f"Number of Transactions: {len(sales)}\n"
    text += f"Total Revenue: ${revenue:.2f}\n"
    text += f"Average Sale: ${revenue / len(sales):.2f}\n\n"

    for sale in sales:
        text += format_sale(sale) + "\n"

    return text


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
        print_sale(sale)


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

    print("\n========== SALES FOR THIS DATE ==========")

    for sale in daily_sales:
        print_sale(sale)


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
