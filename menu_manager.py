from data_store import load_data, save_data
from helpers import (
    get_text,
    get_positive_number,
    get_non_negative_int
)
from inventory import add_stock_record, get_stock


MENU_FILE = "menu.csv"
MENU_FIELDS = ["product_id", "name", "category", "price"]


def find_product(products, product_id):
    """Find a product using its ID."""
    for product in products:
        if product["product_id"].upper() == product_id.upper():
            return product
    return None

def view_products():
    """Display all available products."""
    products = load_data(MENU_FILE)

    print("\n========== PRODUCT LIST ==========")

    valid_products = []

    for product in products:

        # Skip repeated CSV header rows
        if product["product_id"].strip().lower() == "product_id":
            continue

        try:
            price = float(product["price"])
        except (ValueError, TypeError):
            print("Skipping invalid product record:", product)
            continue

        valid_products.append(product)

        print("----------------------------------")
        print("Product ID:", product["product_id"])
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Price: ${:.2f}".format(price))
        print("Stock:", get_stock(product["product_id"]))

    if not valid_products:
        print("No products available.")

    print("----------------------------------")
    input("Press Enter to return to the menu...")


def add_product():
    """Add a new product and its starting inventory."""
    print("\n========== ADD NEW PRODUCT ==========")
    print("Enter B at any prompt to cancel.")

    product_id = input("Enter product ID: ").strip().upper()
    if product_id.upper() == "B":
        print("Product addition cancelled.")
        return

    products = load_data(MENU_FILE)

    if find_product(products, product_id):
        print("Error: Product ID already exists.")
        return

    try:
        name = get_text("Enter product name: ")
        category = get_text("Enter product category: ")
        price = get_positive_number("Enter product price: ")
        quantity = get_non_negative_int("Enter starting stock: ")
        reorder_level = get_non_negative_int("Enter reorder level: ")

        new_product = {
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": f"{price:.2f}"
        }

        products.append(new_product)
        save_data(MENU_FILE, products, MENU_FIELDS)

        add_stock_record(product_id, quantity, reorder_level)

        print("Product added successfully!")

    except ValueError as error:
        print("Error:", error)


def update_product():
    """Update a product's name, category or price."""
    products = load_data(MENU_FILE)

    print("\n========== UPDATE PRODUCT ==========")

    if not products:
        print("No products available.")
        return

    product_id = input(
        "Enter product ID (B to go back): "
    ).strip().upper()

    if product_id == "B":
        return

    product = find_product(products, product_id)

    if product is None:
        print("Product ID not found.")
        return

    print("\nCurrent Product Details")
    print("Name:", product["name"])
    print("Category:", product["category"])
    print("Price:", product["price"])

    print("\n1. Update Name")
    print("2. Update Category")
    print("3. Update Price")
    print("4. Back")

    choice = input("Select an option: ").strip()

    try:
        if choice == "1":
            product["name"] = get_text("Enter new name: ")

        elif choice == "2":
            product["category"] = get_text("Enter new category: ")

        elif choice == "3":
            price = get_positive_number("Enter new price: ")
            product["price"] = f"{price:.2f}"

        elif choice == "4":
            print("Update cancelled.")
            return

        else:
            print("Invalid option.")
            return

        save_data(MENU_FILE, products, MENU_FIELDS)
        print("Product updated successfully!")

    except ValueError as error:
        print("Error:", error)


def remove_product():
    """Remove a product only when its stock is zero."""
    products = load_data(MENU_FILE)

    print("\n========== REMOVE PRODUCT ==========")

    if not products:
        print("No products available.")
        return

    product_id = input(
        "Enter product ID (B to go back): "
    ).strip().upper()

    if product_id == "B":
        return

    product = find_product(products, product_id)

    if product is None:
        print("Product ID not found.")
        return

    stock = get_stock(product_id)

    if stock > 0:
        print(
            "This product still has stock.",
            "Its inventory must be cleared before removal."
        )
        return

    print("\nProduct:", product["name"])
    confirm = input("Are you sure you want to remove it? (Y/N): ")
    
    if confirm.strip().upper() != "Y":
        print("Removal cancelled.")
        return

    products.remove(product)
    save_data(MENU_FILE, products, MENU_FIELDS)

    print("Product removed successfully!")


def manage_menu():
    """Display the menu management options."""
    while True:
        print("\n========== MENU MANAGEMENT ==========")
        print("1. View Products")
        print("2. Add Product")
        print("3. Update Product")
        print("4. Remove Product")
        print("5. Back to Main Menu")
        print("=====================================")

        choice = input("Select an option: ").strip()

        if choice == "1":
            view_products()

        elif choice == "2":
            add_product()

        elif choice == "3":
            update_product()

        elif choice == "4":
            remove_product()

        elif choice == "5":
            print("Returning to main menu...")
            break

        else:
            print("Invalid option. Please select 1-5.")
