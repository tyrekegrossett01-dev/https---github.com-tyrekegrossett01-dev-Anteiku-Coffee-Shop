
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
from inventory import manage_inventory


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


# STEP 1: DISPLAY DASHBOARD

def display_dashboard():
    print("\n")
    print("=" * 50)
    print("          ANTEIKU COFFEE SHOP")
    print("       MANAGEMENT SYSTEM DASHBOARD")
    print("=" * 50)

    print("\nWelcome to Anteiku Coffee Shop Management System!")

    print("\nLogged in successfully.")
    print("You are now accessing the staff dashboard.")

    print("\nAvailable System Features:")
    print("------------------------------------------")
    print("1. View Products")
    print("2. Add New Product")
    print("3. Update Product")
    print("4. Manage Orders")
    print("5. Process Payments")
    print("6. Manage Inventory")
    print("7. Generate Sales Reports")
    print("8. View Orders")
    print("9. Exit")
    print("------------------------------------------")

    print("\nPlease select an option from the main menu.")
    print("=" * 50)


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
    print("8. View Orders")
    print("9. Exit")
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

    product = None

    for item in products:
        if item["product_id"] == product_id:
            product = item
            break

    if product is None:
        print("Product ID not found.")
        return

    print("\nProduct found!")
    print("Name:", product["name"])
    print("Category:", product["category"])
    print("Price:", product["price"])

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
        product["price"] = get_positive_number(
            "Enter the new price: "
        )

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
def manage_orders():
    # Create and manage customer orders
    pass



def process_payment():
    orders = load_data("orders.csv")

    pending_orders = [
        order for order in orders
        if order["status"] == "Pending"
    ]

    if not pending_orders:
        print("\nNo pending orders available.")
        return

    print("\n========== PENDING ORDERS ==========")

    for order in pending_orders:
        print(
            f"{order['order_id']} | "
            f"{order['product_name']} | "
            f"Quantity: {order['quantity']} | "
            f"Total: ${float(order['total']):.2f}"
        )

    order_id = get_text("\nEnter the order number: ")

    selected_order = None

    for order in pending_orders:
        if order["order_id"] == order_id:
            selected_order = order
            break

    if selected_order is None:
        print("Order not found.")
        return

    total = float(selected_order["total"])

    print("\n========== PAYMENT DETAILS ==========")
    print("Order Number:", order_id)
    print("Customer Amount Due: ${:.2f}".format(total))

    amount_paid = get_positive_number(
        "Enter amount paid: $"
    )

    if amount_paid < total:
        print("Insufficient payment.")
        print("The order remains pending.")
        return

    change = amount_paid - total

    sale = {
        "order_id": selected_order["order_id"],
        "product_id": selected_order["product_id"],
        "product_name": selected_order["product_name"],
        "quantity": selected_order["quantity"],
        "unit_price": selected_order["unit_price"],
        "total": selected_order["total"],
        "amount_paid": amount_paid,
        "change": change,
        "date": selected_order["date"]
    }

    append_data(
        "sales.csv",
        [
            "order_id",
            "product_id",
            "product_name",
            "quantity",
            "unit_price",
            "total",
            "amount_paid",
            "change",
            "date"
        ],
        sale
    )

    selected_order["status"] = "Paid"

    save_data(
        "orders.csv",
        [
            "order_id",
            "product_id",
            "product_name",
            "quantity",
            "unit_price",
            "total",
            "date",
            "status"
        ],
        orders
    )

    print("\n========== PAYMENT RECEIPT ==========")
    print("Order Number:", order_id)
    print("Amount Due: ${:.2f}".format(total))
    print("Amount Paid: ${:.2f}".format(amount_paid))
    print("Change: ${:.2f}".format(change))
    print("Payment successful!")
    print("=====================================")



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
        return

    quantity = get_positive_int("Enter quantity: ")

    unit_price = float(selected_product["price"])
    total = quantity * unit_price

    print("\n========== ORDER SUMMARY ==========")
    print("Product:", selected_product["name"])
    print("Quantity:", quantity)
    print(f"Unit Price: ${unit_price:.2f}")
    print(f"Order Total: ${total:.2f}")

    existing_orders = load_data("orders.csv")

    order_numbers = []

    for order in existing_orders:
        try:
            number = int(order["order_id"].replace("ORD", ""))
            order_numbers.append(number)
        except (ValueError, KeyError):
            continue

    next_number = max(order_numbers, default=0) + 1
    order_id = f"ORD{next_number:03d}"

    order_date = get_date("Enter order date (YYYY-MM-DD): ")

    new_order = {
        "order_id": order_id,
        "product_id": selected_product["product_id"],
        "product_name": selected_product["name"],
        "quantity": quantity,
        "unit_price": unit_price,
        "total": total,
        "date": order_date,
        "status": "Pending"
    }

    append_data(
        "orders.csv",
        [
            "order_id",
            "product_id",
            "product_name",
            "quantity",
            "unit_price",
            "total",
            "date",
            "status"
        ],
        new_order
    )

    print("Order saved successfully!")
    print("Order Number:", order_id)
    print("Payment Status: Pending")


def view_orders():
    orders = load_data("orders.csv")

    print("\n========== ALL CUSTOMER ORDERS ==========")

    if not orders:
        print("No orders found.")
        return

    for order in orders:
        print(
            f"Order ID: {order['order_id']} | "
            f"Product: {order['product_name']} | "
            f"Quantity: {order['quantity']} | "
            f"Total: ${float(order['total']):.2f} | "
            f"Status: {order['status']}"
        )

    print("=========================================")



# STEP 7: GENERATE SALES REPORTS
def generate_reports():
    # Display sales information
    pass

# ==========================================
# STEP 8: MAIN PROGRAM
# ==========================================

def main():
    if login():
        display_dashboard()

        while True:
            display_menu()

            choice = input("Select an option: ").strip()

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
                view_orders()

            elif choice == "9":
                print("Thank you for using Anteiku!")
                print("Have a great day!")
                break

            else:
                print("Invalid option. Please select 1-9.")

    else:
        print("Login unsuccessful. System shutting down.")


# ==========================================
# STEP 9: RUN THE PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
