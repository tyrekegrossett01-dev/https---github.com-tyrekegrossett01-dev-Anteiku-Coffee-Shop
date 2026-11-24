
# ==========================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: project.py
# Main Application
# ==========================================

# Import reusable functions
from data_store import load_data, save_data, append_data
from helpers import (
    get_text,
    get_positive_number,
    get_positive_int,
    get_date
)


# STEP 1: STAFF LOGIN
def login():
    attempts = 0
    max_attempts = 3

    users = load_data("users.csv")
    print(users)

    while attempts < max_attempts:
        username = input("Enter username: ")
        password = input("Enter password: ")

        for user in users:
            if user["username"] == username and user["password"] == password:
                print("Login successful!")
                print("Welcome", username)
                return True

        print("Invalid username or password.")
        attempts += 1

    print("Maximum login attempts reached. Access denied.")
    return False

# STEP 2: DISPLAY DASHBOARD
def display_dashboard():
    # Display the main dashboard
    print("\n========== ANTEIKU COFFEE SHOP ==========")
print("Welcome to the Management System")
print("=========================================")


# STEP 3: DISPLAY MAIN MENU
# DISPLAY MAIN MENU
def display_menu():
    print("\n========== ANTEIKU MAIN MENU ==========")
    print("1. View Products")
    print("2. Add New Product")
    print("3. Update Product")
    print("4. Manage Orders")
    print("5. Process Payments")
    print("6. Manage Inventory")
    print("7. Generate Sales Reports")
    print("8. Exit")
    print("=======================================")

def view_products():
    products = load_data("menu.csv")

    print("\n========== PRODUCT LIST ==========")

    if not products:
        print("No products available.")
        return

    for product in products:
        print(
            f"ID: {product['product_id']}, "
            f"Name: {product['name']}, "
            f"Category: {product['category']}, "
            f"Price: ${float(product['price']):.2f}"
        )

    print("===================================")

def add_product():
    products = load_data("menu.csv")

    product_id = get_text("Enter product ID: ")

    for product in products:
        if product["product_id"] == product_id:
            print("Product ID already exists.")
            return

    name = get_text("Enter product name: ")
    category = get_text("Enter product category: ")
    price = get_positive_number("Enter product price: ")

    new_product = {
        "product_id": product_id,
        "name": name,
        "category": category,
        "price": price
    }

    append_data(
        "menu.csv",
        ["product_id", "name", "category", "price"],
        new_product
    )

    print("Product added successfully!")

def update_product():
    products = load_data("menu.csv")

    if not products:
        print("No products available to update.")
        return

    product_id = get_text("Enter the product ID to update: ")

    product_found = False

    for product in products:
        if product["product_id"] == product_id:
            product_found = True

            print("Product found!")
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Price:", product["price"])

            break

    if not product_found:
        print("Product ID not found.")
        return
        print("\nWhat would you like to update?")
    print("1. Product Name")
    print("2. Product Category")
    print("3. Product Price")

    choice = input("Select an option: ")

    if choice == "1":
        product["name"] = get_text("Enter the new product name: ")

    elif choice == "2":
        product["category"] = get_text("Enter the new category: ")

    elif choice == "3":
        product["price"] = get_positive_number("Enter the new price: ")

    else:
        print("Invalid option.")
        return

    save_data(
        "menu.csv",
        ["product_id", "name", "category", "price"],
        products
    )

    print("Product updated successfully!")

# STEP 4: MANAGE ORDERSdef add_product():
    products = load_data("menu.csv")

    product_id = get_text("Enter product ID: ")

    for product in products:
        if product["product_id"] == product_id:
            print("Product ID already exists.")
            return

    name = get_text("Enter product name: ")
    category = get_text("Enter product category: ")
    price = get_positive_number("Enter product price: ")

    new_product = {
        "product_id": product_id,
        "name": name,
        "category": category,
        "price": price
    }

    append_data(
        "menu.csv",
        ["product_id", "name", "category", "price"],
        new_product
    )

    print("Product added successfully!")


def manage_orders():
    # Create and manage customer orders
    pass


# STEP 5: PROCESS PAYMENTS
def process_payment():
    # Calculate and record payments
    pass


# STEP 6: MANAGE INVENTORY
def manage_orders():
    while True:
        print("\n========== ORDER MANAGEMENT ==========")
        print("1. Create New Order")
        print("2. View Orders")
        print("3. Return to Main Menu")
        print("======================================")

        choice = input("Select an option: ")

        if choice == "1":
            create_order()

        elif choice == "2":
            view_orders()

        elif choice == "3":
            break

        else:
            print("Invalid option. Try again.")

def create_order():
    products = load_data("menu.csv")

    if not products:
        print("No products available.")
        return

    print("\n========== AVAILABLE PRODUCTS ==========")

    for product in products:
        print(
            f"{product['product_id']} - "
            f"{product['name']} - "
            f"${float(product['price']):.2f}"
        )

    product_id = get_text("Enter the product ID: ")

    selected_product = None

    for product in products:
        if product["product_id"] == product_id:
            selected_product = product
            break

    if selected_product is None:
        print("Product not found.")

    quantity = get_positive_int("Enter quantity: ")

    unit_price = float(selected_product["price"])

    total = quantity * unit_price

    print("\n========== ORDER SUMMARY ==========")
    print("Product:", selected_product["name"])
    print("Quantity:", quantity)
    print(f"Unit Price: ${unit_price:.2f}")
    print(f"Order Total: ${total:.2f}")

        existing_orders = load_data("sales.csv")

    order_numbers = []

    for order in existing_orders:
        try:
            number = int(order["order_id"].replace("ORD", ""))
            order_numbers.append(number)
        except (ValueError, KeyError):
            continue

    next_number = max(order_numbers, default=0) + 1

    order_id = f"ORD{next_number:03d}"

    date = get_date("Enter order date (YYYY-MM-DD): ")

    new_order = {
        "order_id": order_id,
        "product_id": selected_product["product_id"],
        "product_name": selected_product["name"],
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total,
        "date": date
    }

    append_data(
        "sales.csv",
        ["order_id", "product_id", "product_name",
         "quantity", "unit_price", "total", "date"],
        new_order
    )

    print("Order saved successfully!")


def view_orders():
    print("View Orders selected.")

# STEP 7: GENERATE SALES REPORTS
def generate_reports():
    # Display sales information
    pass


# STEP 8: MAIN PROGRAM
def main():
    if login():
        display_dashboard()

        while True:
            display_menu()

            choice = input("Select an option: ")

            if choice == "1":
                view_products()

            elif choice == "2":
                add_product()

            elif choice == "3":
                update_product()

            elif choice == "4":
                manage_orders()

            elif choice == "5":
                process_payment()

            elif choice == "6":
                manage_inventory()

            elif choice == "7":
                generate_reports()

            elif choice == "8":
                print("Thank you for using Anteiku!")
                break

            else:
                print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
# STEP 9: RUN THE PROGRAM
if __name__ == "__main__":
    main()
