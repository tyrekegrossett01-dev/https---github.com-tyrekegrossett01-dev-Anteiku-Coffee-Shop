from data_store import load_data
from inventory import load_inventory

SALES_FILE = "sales.csv"
ORDERS_FILE = "orders.csv"


# LOAD SALES
def load_sales():
    return load_data(SALES_FILE)


# DISPLAY ALL SALES

def view_all_sales():

    sales = load_sales()

    print("\n========== ALL SALES ==========")

    if not sales:
        print("No sales records found.")
        return

    total_revenue = 0

    for sale in sales:

        amount = float(sale.get("total", 0))
        total_revenue += amount

        print("-" * 45)
        print(f"Order ID: {sale.get('order_id', '')}")
        print(f"Product: {sale.get('product_name', '')}")
        print(f"Quantity: {sale.get('quantity', '')}")
        print(f"Total: ${amount:.2f}")
        print(f"Date: {sale.get('date', '')}")

    print("-" * 45)
    print(f"Total Revenue: ${total_revenue:.2f}")


# DAILY SALES REPORT

def daily_sales_report():

    sales = load_sales()

    report_date = input(
        "\nEnter report date (YYYY-MM-DD): "
    ).strip()

    matching_sales = [
        sale for sale in sales
        if sale.get("date") == report_date
    ]

    print(f"\n========== SALES REPORT: {report_date} ==========")

    if not matching_sales:
        print("No sales found for this date.")
        return

    total_revenue = 0
    total_items = 0

    for sale in matching_sales:

        amount = float(sale.get("total", 0))
        quantity = int(sale.get("quantity", 0))

        total_revenue += amount
        total_items += quantity

        print(
            f"{sale.get('product_name', '')} | "
            f"Quantity: {quantity} | "
            f"Total: ${amount:.2f}"
        )

    print("-" * 45)
    print(f"Number of Sales: {len(matching_sales)}")
    print(f"Items Sold: {total_items}")
    print(f"Daily Revenue: ${total_revenue:.2f}")

#BESTSELLING PRODUCTS

def best_selling_products():

    sales = load_sales()

    print("\n========== BEST-SELLING PRODUCTS ==========")

    if not sales:
        print("No sales records available.")
        return

    product_totals = {}

    for sale in sales:

        product_name = sale.get("product_name", "Unknown")
        quantity = int(sale.get("quantity", 0))

        product_totals[product_name] = (
            product_totals.get(product_name, 0) + quantity
        )

    sorted_products = sorted(
        product_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for rank, (name, quantity) in enumerate(
        sorted_products, start=1
    ):
        print(f"{rank}. {name} - {quantity} sold")


# REVENUE SUMMARY

def revenue_summary():

    sales = load_sales()

    print("\n========== REVENUE SUMMARY ==========")

    if not sales:
        print("No sales records available.")
        return

    total_revenue = sum(
        float(sale.get("total", 0))
        for sale in sales
    )

    total_items = sum(
        int(sale.get("quantity", 0))
        for sale in sales
    )

    print(f"Total Transactions: {len(sales)}")
    print(f"Total Items Sold: {total_items}")
    print(f"Total Revenue: ${total_revenue:.2f}")



# LOW STOCK REPORT

def inventory_report():

    inventory = load_inventory()

    print("\n========== INVENTORY REPORT ==========")

    if not inventory:
        print("No inventory records found.")
        return

    low_stock_found = False

    for item in inventory:

        quantity = int(item["quantity"])
        reorder_level = int(item["reorder_level"])

        if quantity <= reorder_level:

            low_stock_found = True

            print(
                f"Product ID: {item['product_id']} | "
                f"Quantity: {quantity} | "
                f"Reorder Level: {reorder_level}"
            )

    if not low_stock_found:
        print("All products have sufficient stock.")


# MANAGE REPORTS MENU


def manage_reports():

    while True:

        print("\n========== REPORTS MANAGEMENT ==========")
        print("1. View All Sales")
        print("2. Daily Sales Report")
        print("3. Best-Selling Products")
        print("4. Revenue Summary")
        print("5. Low Stock Report")
        print("6. Back")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            view_all_sales()

        elif choice == "2":
            daily_sales_report()

        elif choice == "3":
            best_selling_products()

        elif choice == "4":
            revenue_summary()

        elif choice == "5":
            inventory_report()

        elif choice == "6":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")


# =========================================
# FUNCTIONS USED BY THE WINDOW VERSION (gui.py)
# =========================================

def get_daily_sales(sales, report_date):
    """Return only the sales made on report_date (YYYY-MM-DD)."""
    return [sale for sale in sales if sale.get("date") == report_date]


def build_report_text(sales, title):
    """Build a sales report as text for the report window."""
    lines = ["=" * 46, title, "=" * 46]

    if not sales:
        lines.append("No sales recorded for this period.")
        return "\n".join(lines)

    total_revenue = 0
    total_items = 0
    product_totals = {}

    for sale in sales:
        amount = float(sale.get("total", 0))
        quantity = int(sale.get("quantity", 0))
        name = sale.get("product_name", "Unknown")

        total_revenue += amount
        total_items += quantity
        product_totals[name] = product_totals.get(name, 0) + quantity

        lines.append(
            f"{sale.get('order_id', ''):<7} {name:<20} "
            f"x{quantity:<3} ${amount:>9.2f}"
        )

    best_name, best_quantity = max(product_totals.items(),
                                   key=lambda item: item[1])

    lines.append("-" * 46)
    lines.append(f"Number of sales:  {len(sales)}")
    lines.append(f"Items sold:       {total_items}")
    lines.append(f"Total revenue:    ${total_revenue:.2f}")
    lines.append(f"Best seller:      {best_name} ({best_quantity} sold)")

    return "\n".join(lines)
