"""
ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
inventory.py

Handles inventory records, restocking,
stock deductions and low-stock monitoring.

inventory.csv columns: product_id, quantity, reorder_level
(product_id matches the product_id column in menu.csv)
"""

from data_store import load_data, save_data
from helpers import get_text, get_positive_int

INVENTORY_FILE = "inventory.csv"
INVENTORY_FIELDS = ["product_id", "quantity", "reorder_level"]


def load_inventory():
    """Load inventory records from the CSV file.

    Returns a dictionary: product_id -> {"quantity": int, "reorder_level": int}
    """

    inventory = {}

    for row in load_data(INVENTORY_FILE):
        try:
            inventory[row["product_id"]] = {
                "quantity": int(row["quantity"]),
                "reorder_level": int(row["reorder_level"])
            }
        except (KeyError, ValueError):
            # Skip a damaged row instead of crashing the program.
            continue

    return inventory


def save_inventory(inventory):
    """Save inventory records to the CSV file."""

    rows = []

    for product_id, details in inventory.items():
        rows.append({
            "product_id": product_id,
            "quantity": details["quantity"],
            "reorder_level": details["reorder_level"]
        })

    save_data(INVENTORY_FILE, rows, INVENTORY_FIELDS)


def get_product_names():
    """Return a dictionary of product_id -> product name from menu.csv."""

    names = {}

    for product in load_data("menu.csv"):
        names[product["product_id"]] = product["name"]

    return names


def get_stock(product_id):
    """Return how many units of a product are in stock (0 if no record)."""

    inventory = load_inventory()

    if product_id not in inventory:
        return 0

    return inventory[product_id]["quantity"]


def add_stock_record(product_id, quantity, reorder_level):
    """Create the inventory record for a newly added product."""

    inventory = load_inventory()

    inventory[product_id] = {
        "quantity": quantity,
        "reorder_level": reorder_level
    }

    save_inventory(inventory)


def restock(inventory, product_id, amount):
    """Increase the stock quantity of a product."""

    if product_id not in inventory:
        raise ValueError("Product ID does not exist.")

    if not isinstance(amount, int) or amount <= 0:
        raise ValueError("Enter a positive whole number.")

    inventory[product_id]["quantity"] += amount

    save_inventory(inventory)

    return inventory[product_id]["quantity"]


def deduct_stock(inventory, order_items):
    """Deduct stock after a successful payment.

    order_items is a list such as [{"product_id": "P001", "quantity": 2}]
    """

    # Check every item before changing any stock.
    for item in order_items:
        product_id = item["product_id"]
        quantity = item["quantity"]

        if product_id not in inventory:
            raise ValueError(f"Product {product_id} has no stock record.")

        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Order quantity must be positive.")

        if inventory[product_id]["quantity"] < quantity:
            raise ValueError(
                f"Insufficient stock for {product_id}. "
                f"Only {inventory[product_id]['quantity']} left."
            )

    # Deduct stock after all checks pass.
    for item in order_items:
        inventory[item["product_id"]]["quantity"] -= item["quantity"]

    save_inventory(inventory)


def low_stock_items(inventory):
    """Return products at or below their reorder level."""

    low_stock = {}

    for product_id, details in inventory.items():
        if details["quantity"] <= details["reorder_level"]:
            low_stock[product_id] = details

    return low_stock


def stock_status(details):
    """Return OK, LOW or OUT OF STOCK for one inventory record."""

    if details["quantity"] == 0:
        return "OUT OF STOCK"

    if details["quantity"] <= details["reorder_level"]:
        return "LOW"

    return "OK"


def inventory_report():
    """Display the inventory and low-stock report."""

    inventory = load_inventory()
    names = get_product_names()

    print("\n========== ANTEIKU INVENTORY ==========")

    if not inventory:
        print("No inventory records found.")
        return

    print(f"{'ID':<8}{'Product':<20}{'Quantity':<10}"
          f"{'Reorder':<10}{'Status'}")
    print("-" * 60)

    for product_id, details in inventory.items():
        print(
            f"{product_id:<8}"
            f"{names.get(product_id, 'Unknown'):<20}"
            f"{details['quantity']:<10}"
            f"{details['reorder_level']:<10}"
            f"{stock_status(details)}"
        )

    show_low_stock(inventory)


def show_low_stock(inventory):
    """Display only the products that need restocking."""

    names = get_product_names()
    low_stock = low_stock_items(inventory)

    print("\n========== LOW STOCK ALERT ==========")

    if not low_stock:
        print("No products currently require restocking.")
        return

    for product_id, details in low_stock.items():
        print(
            f"{product_id} ({names.get(product_id, 'Unknown')}): "
            f"{details['quantity']} units remaining "
            f"(Reorder level: {details['reorder_level']}) "
            f"- {stock_status(details)}"
        )


def manage_inventory():
    """Provide a simple terminal inventory management menu."""

    while True:
        print("\n========== MANAGE INVENTORY ==========")
        print("1. View Inventory")
        print("2. Restock Product")
        print("3. View Low Stock")
        print("4. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            inventory_report()

        elif choice == "2":
            inventory = load_inventory()

            product_id = get_text("Enter Product ID: ").upper()
            amount = get_positive_int("Enter quantity to add: ")

            try:
                new_quantity = restock(inventory, product_id, amount)
                print("Stock updated successfully.")
                print("New quantity:", new_quantity)

            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            show_low_stock(load_inventory())

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")
