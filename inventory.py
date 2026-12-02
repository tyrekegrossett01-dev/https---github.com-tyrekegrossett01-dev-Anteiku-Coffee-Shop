
"""
ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
inventory.py

Handles inventory records, restocking,
stock deductions and low-stock monitoring.
"""

import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INVENTORY_FILE = os.path.join(BASE_DIR, "inventory.csv")


def load_inventory():
    """Load inventory records from the CSV file."""

    inventory = {}

    if not os.path.exists(INVENTORY_FILE):
        return inventory

    with open(INVENTORY_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            product_id = row["id"]

            inventory[product_id] = {
                "quantity": int(row["quantity"]),
                "reorder_level": int(row["reorder_level"])
            }

    return inventory


def save_inventory(inventory):
    """Save inventory records to the CSV file."""

    with open(INVENTORY_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["id", "quantity", "reorder_level"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for product_id, details in inventory.items():
            writer.writerow({
                "id": product_id,
                "quantity": details["quantity"],
                "reorder_level": details["reorder_level"]
            })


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
    """Deduct stock after a successful payment."""

    # Check every item before changing any stock.
    for item in order_items:
        product_id = item["id"]
        quantity = item["quantity"]

        if product_id not in inventory:
            raise ValueError(f"Product {product_id} not found.")

        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Order quantity must be positive.")

        if inventory[product_id]["quantity"] < quantity:
            raise ValueError(
                f"Insufficient stock for {product_id}."
            )

    # Deduct stock after all checks pass.
    for item in order_items:
        product_id = item["id"]
        quantity = item["quantity"]

        inventory[product_id]["quantity"] -= quantity

    save_inventory(inventory)


def low_stock_items(inventory):
    """Return products at or below their reorder level."""

    low_stock = {}

    for product_id, details in inventory.items():
        if details["quantity"] <= details["reorder_level"]:
            low_stock[product_id] = details

    return low_stock


def inventory_report():
    """Display the inventory and low-stock report."""

    inventory = load_inventory()

    print("\n========== ANTEIKU INVENTORY ==========")
    print(f"{'Product ID':<15}{'Quantity':<15}{'Reorder Level':<15}")
    print("-" * 45)

    if not inventory:
        print("No inventory records found.")
        return

    for product_id, details in inventory.items():
        print(
            f"{product_id:<15}"
            f"{details['quantity']:<15}"
            f"{details['reorder_level']:<15}"
        )

    print("\n========== LOW STOCK ALERT ==========")

    low_stock = low_stock_items(inventory)

    if not low_stock:
        print("No products currently require restocking.")
    else:
        for product_id, details in low_stock.items():
            print(
                f"{product_id}: {details['quantity']} units remaining "
                f"(Reorder level: {details['reorder_level']})"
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

            product_id = input("Enter Product ID: ").strip()

            try:
                amount = int(input("Enter quantity to add: "))

                new_quantity = restock(
                    inventory, product_id, amount
                )

                print("Stock updated successfully.")
                print("New quantity:", new_quantity)

            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            inventory = load_inventory()
            low_stock = low_stock_items(inventory)

            print("\n========== LOW STOCK PRODUCTS ==========")

            if not low_stock:
                print("No low-stock products.")
            else:
                for product_id, details in low_stock.items():
                    print(
                        product_id,
                        "- Quantity:", details["quantity"],
                        "- Reorder level:", details["reorder_level"]
                    )

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")
