import os
import csv

from data_store import load_data, save_data, append_data
from helpers import get_text, get_positive_int, get_non_negative_int


INVENTORY_FILE = "inventory.csv"

INVENTORY_FIELDS = [
    "product_id",
    "quantity",
    "reorder_level"
]


# LOAD INVENTORY

def load_inventory():
    """Load all inventory records."""

    return load_data(INVENTORY_FILE)


# GET PRODUCT STOCK

def get_stock(product_id):
    """Return the current stock quantity for a product."""

    inventory = load_inventory()

    for item in inventory:
        if item["product_id"] == str(product_id):
            return int(item["quantity"])

    return 0


#
# ADD STOCK RECORD
def add_stock_record(product_id, quantity, reorder_level=5):
    """Create a stock record or add quantity to an existing record."""

    inventory = load_inventory()

    for item in inventory:
        if item["product_id"] == str(product_id):

            item["quantity"] = str(
                int(item["quantity"]) + int(quantity)
            )

            item["reorder_level"] = str(reorder_level)

            save_data(
                INVENTORY_FILE,
                inventory,
                INVENTORY_FIELDS
            )

            return

    new_record = {
        "product_id": str(product_id),
        "quantity": str(quantity),
        "reorder_level": str(reorder_level)
    }

    append_data(
        INVENTORY_FILE,
        new_record,
        fieldnames=INVENTORY_FIELDS
    )


# DEDUCT STOCK

def deduct_stock(product_id, quantity):
    """Deduct stock when a customer order is placed."""

    inventory = load_inventory()

    for item in inventory:

        if item["product_id"] == str(product_id):

            current_quantity = int(item["quantity"])
            quantity = int(quantity)

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                return False

            if current_quantity < quantity:
                print("Insufficient stock available.")
                return False

            item["quantity"] = str(
                current_quantity - quantity
            )

            save_data(
                INVENTORY_FILE,
                inventory,
                INVENTORY_FIELDS
            )

            return True

    print("Product not found in inventory.")
    return False


# VIEW INVENTORY

def view_inventory():

    inventory = load_inventory()

    print("\n========== INVENTORY ==========")

    if not inventory:
        print("No inventory records found.")
        return

    print(
        f"{'Product ID':<15}"
        f"{'Quantity':<15}"
        f"{'Reorder Level':<15}"
        f"{'Status'}"
    )

    print("-" * 60)

    for item in inventory:

        quantity = int(item["quantity"])
        reorder_level = int(item["reorder_level"])

        if quantity <= reorder_level:
            status = "LOW STOCK"
        else:
            status = "In Stock"

        print(
            f"{item['product_id']:<15}"
            f"{quantity:<15}"
            f"{reorder_level:<15}"
            f"{status}"
        )


# ADD STOCK

def add_inventory_stock():

    print("\n========== ADD STOCK ==========")

    product_id = get_text(
        "Enter Product ID (B to go back): "
    )

    if product_id.upper() == "B":
        return

    inventory = load_inventory()

    found = False

    for item in inventory:
        if item["product_id"] == product_id:
            found = True
            break

    if not found:
        print("Product not found in inventory.")
        return

    quantity = get_positive_int(
        "Enter quantity to add: "
    )

    add_stock_record(product_id, quantity)

    print("Stock added successfully.")


# UPDATE REORDER LEVEL

def update_reorder_level():

    print("\n========== UPDATE REORDER LEVEL ==========")

    product_id = get_text(
        "Enter Product ID (B to go back): "
    )

    if product_id.upper() == "B":
        return

    inventory = load_inventory()

    for item in inventory:

        if item["product_id"] == product_id:

            new_level = get_non_negative_int(
                "Enter new reorder level: "
            )

            item["reorder_level"] = str(new_level)

            save_data(
                INVENTORY_FILE,
                inventory,
                INVENTORY_FIELDS
            )

            print("Reorder level updated successfully.")
            return

    print("Product not found in inventory.")


# LOW STOCK REPORT

def low_stock_report():

    inventory = load_inventory()

    print("\n========== LOW STOCK REPORT ==========")

    found = False

    for item in inventory:

        quantity = int(item["quantity"])
        reorder_level = int(item["reorder_level"])

        if quantity <= reorder_level:

            found = True

            print(
                f"Product ID: {item['product_id']} | "
                f"Quantity: {quantity} | "
                f"Reorder Level: {reorder_level}"
            )

    if not found:
        print("No low-stock products found.")


# MANAGE INVENTORY MENU

def manage_inventory():

    while True:

        print("\n========== INVENTORY MANAGEMENT ==========")
        print("1. View Inventory")
        print("2. Add Stock")
        print("3. Update Reorder Level")
        print("4. Low Stock Report")
        print("5. Back")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            view_inventory()

        elif choice == "2":
            add_inventory_stock()

        elif choice == "3":
            update_reorder_level()

        elif choice == "4":
            low_stock_report()

        elif choice == "5":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")


# =========================================
# FUNCTIONS USED BY THE WINDOW VERSION (gui.py)
# =========================================

def inventory_by_id():
    """Return the inventory as a dictionary keyed by product ID.

    Each value is {"quantity": int, "reorder_level": int}.
    """
    stock = {}

    for item in load_inventory():
        stock[item["product_id"]] = {
            "quantity": int(item["quantity"]),
            "reorder_level": int(item["reorder_level"])
        }

    return stock


def get_product_names():
    """Return a dictionary of product ID -> product name from menu.csv."""
    return {
        product["product_id"]: product["name"]
        for product in load_data("menu.csv")
    }


def stock_status(details):
    """Return OK, LOW or OUT OF STOCK for one inventory record."""
    if details["quantity"] == 0:
        return "OUT OF STOCK"

    if details["quantity"] <= details["reorder_level"]:
        return "LOW"

    return "OK"


def low_stock_items(stock):
    """Return only the products at or below their reorder level."""
    return {
        product_id: details
        for product_id, details in stock.items()
        if details["quantity"] <= details["reorder_level"]
    }


def restock(stock, product_id, amount):
    """Add stock to a product, save inventory.csv, return the new quantity.

    Raises ValueError if the product is not found or the amount is invalid.
    """
    if amount <= 0:
        raise ValueError("Quantity to add must be greater than zero.")

    if product_id not in stock:
        raise ValueError("Product not found in inventory.")

    new_quantity = stock[product_id]["quantity"] + amount

    add_stock_record(product_id, amount, stock[product_id]["reorder_level"])

    return new_quantity
