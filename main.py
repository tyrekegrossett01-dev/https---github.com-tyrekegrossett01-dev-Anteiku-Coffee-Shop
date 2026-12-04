from datetime import datetime

# Import reusable functions
from orders import manage_orders
from menu_manager import manage_menu
from data_store import load_data, save_data, append_data, get_path
from helpers import (
    get_text,
    get_positive_number,
    get_positive_int,
    get_non_negative_int
)
from inventory import (
    manage_inventory,
    load_inventory,
    deduct_stock,
    add_stock_record,
    get_stock
)
from reports import manage_reports


# CSV FILES AND THEIR COLUMNS

MENU_FILE = "menu.csv"
ORDERS_FILE = "orders.csv"
SALES_FILE = "sales.csv"
USERS_FILE = "users.csv"

MENU_FIELDS = ["product_id", "name", "category", "price"]

ORDER_FIELDS = [
    "order_id",
    "product_id",
    "product_name",
    "quantity",
    "unit_price",
    "total",
    "date",
    "status"
]

SALES_FIELDS = [
    "order_id",
    "product_id",
    "product_name",
    "quantity",
    "unit_price",
    "total",
    "amount_paid",
    "change",
    "date",
    "time",
    "cashier"
]

MAX_LOGIN_ATTEMPTS = 3

current_user = ""


# LOGIC FUNCTIONS (used by the terminal menus AND gui.py)

def check_login(username, password):
    """Return True if the username and password match an account."""
    for user in load_data(USERS_FILE):
        if user["username"] == username and user["password"] == password:
            return True
    return False


def find_product(products, product_id):
    """Return the product with this ID, or None if there is none."""
    for product in products:
        if product["product_id"] == product_id:
            return product
    return None


def create_product(product_id, name, category, price,
                   quantity, reorder_level):
    """Save a new product to menu.csv and its stock to inventory.csv.

    Raises ValueError if a value is invalid or the ID already exists.
    """
    product_id = product_id.strip().upper()
    name = name.strip()
    category = category.strip()

    if not product_id or not name or not category:
        raise ValueError("Product ID, name and category cannot be empty.")

    if find_product(load_data(MENU_FILE), product_id) is not None:
        raise ValueError(f"Product ID {product_id} already exists.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    if quantity < 0 or reorder_level < 0:
        raise ValueError("Stock and reorder level cannot be negative.")

    new_product = {
        "product_id": product_id,
        "name": name,
        "category": category,
        "price": f"{price:.2f}"
    }

    append_data(MENU_FILE, new_product, fieldnames=MENU_FIELDS)

    # Every product also needs a stock record in inventory.csv
    add_stock_record(product_id, quantity, reorder_level)


def update_product_details(product_id, name, category, price):
    """Change a product's name, category and price, then save menu.csv.

    Raises ValueError if the product is not found or a value is invalid.
    """
    name = name.strip()
    category = category.strip()

    if not name or not category:
        raise ValueError("Name and category cannot be empty.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    products = load_data(MENU_FILE)
    product = find_product(products, product_id)

    if product is None:
        raise ValueError("Product ID not found.")

    product["name"] = name
    product["category"] = category
    product["price"] = f"{price:.2f}"

    save_data(MENU_FILE, products, MENU_FIELDS)


def next_order_id(existing_orders):
    """Work out the next order number, e.g. ORD001, ORD002 ..."""
    order_numbers = []

    for order in existing_orders:
        try:
            number = int(order["order_id"].replace("ORD", ""))
            order_numbers.append(number)
        except (ValueError, KeyError):
            continue

    next_number = max(order_numbers, default=0) + 1
    return f"ORD{next_number:03d}"


def save_new_order(product_id, quantity):
    """Create a Pending order and save it to orders.csv.

    Returns the new order (a dictionary).
    Raises ValueError if the product is missing or stock is too low.
    """
    product = find_product(load_data(MENU_FILE), product_id.strip().upper())

    if product is None:
        raise ValueError("Product not found.")

    in_stock = get_stock(product["product_id"])

    if in_stock == 0:
        raise ValueError(f"Sorry, {product['name']} is out of stock.")

    if quantity < 1:
        raise ValueError("Quantity must be at least 1.")

    if quantity > in_stock:
        raise ValueError(f"Not enough stock. Only {in_stock} available.")

    unit_price = float(product["price"])
    total = quantity * unit_price

    new_order = {
        "order_id": next_order_id(load_data(ORDERS_FILE)),
        "product_id": product["product_id"],
        "product_name": product["name"],
        "quantity": quantity,
        "unit_price": f"{unit_price:.2f}",
        "total": f"{total:.2f}",
        # Orders are dated today so they appear in today's sales report.
        "date": datetime.now().strftime("%Y-%m-%d"),
        "status": "Pending"
    }
    print("Saving order to:", get_path(ORDERS_FILE))
    print("Order data:", new_order)

    try:
        append_data(ORDERS_FILE, new_order, fieldnames=ORDER_FIELDS)
        print("Orders now in file:", load_data(ORDERS_FILE))
    except Exception as error:
        print("SAVE ERROR:", error)
        raise

    return new_order


def get_pending_orders():
    """Return every order that has not been paid yet."""
    return [
        order for order in load_data(ORDERS_FILE)
        if order["status"] == "Pending"
    ]


def pay_order(order_id, amount_paid, cashier):
    """Take payment for a pending order.

    Checks the payment, takes the items out of stock, saves the sale to
    sales.csv and marks the order Paid.
    Returns (order, total, change).
    Raises ValueError if the order is not found, the payment is too
    small, or there is no longer enough stock.
    """
    orders = load_data(ORDERS_FILE)
    order_id = order_id.strip().upper()

    selected_order = None

    for order in orders:
        if order["order_id"] == order_id and order["status"] == "Pending":
            selected_order = order
            break

    if selected_order is None:
        raise ValueError("Order not found, or it has already been paid.")

    total = float(selected_order["total"])

    if amount_paid < total:
        raise ValueError(
            "Insufficient payment. Still owed: ${:.2f}".format(
                total - amount_paid))

    # Take the items out of stock. If there is not enough stock left
    # (another order may have used it), deduct_stock raises ValueError
    # and nothing is saved.
    deduct_stock(
    selected_order["product_id"],
    int(selected_order["quantity"])
)

    change = amount_paid - total
    now = datetime.now()

    sale = {
        "order_id": selected_order["order_id"],
        "product_id": selected_order["product_id"],
        "product_name": selected_order["product_name"],
        "quantity": selected_order["quantity"],
        "unit_price": selected_order["unit_price"],
        "total": f"{total:.2f}",
        "amount_paid": f"{amount_paid:.2f}",
        "change": f"{change:.2f}",
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "cashier": cashier
    }

    append_data(SALES_FILE, sale, fieldnames=SALES_FIELDS)
    selected_order["status"] = "Paid"
    save_data(ORDERS_FILE, orders, ORDER_FIELDS)

    return selected_order, total, change



# STEP 1: STAFF LOGIN
def login():
    """Ask for a username and password. Allows 3 attempts.

    Returns the username if login succeeds, or None if it fails.
    """
    attempts = 0

    if not load_data(USERS_FILE):
        print("No user accounts found in users.csv.")
        return None

    while attempts < MAX_LOGIN_ATTEMPTS:
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if check_login(username, password):
            print("\nLogin successful!")
            print("Welcome", username)
            return username

        attempts += 1
        print("Invalid username or password.")
        print("Attempts remaining:", MAX_LOGIN_ATTEMPTS - attempts)

    print("Maximum login attempts reached. Access denied.")
    return None


# STEP 2: DISPLAY DASHBOARD
def display_dashboard():
    print("\n")
    print("=" * 50)
    print("          ANTEIKU COFFEE SHOP")
    print("       MANAGEMENT SYSTEM DASHBOARD")
    print("=" * 50)

    print("\nWelcome to Anteiku Coffee Shop Management System!")
    print("Logged in as:", current_user)
    print("You are now accessing the staff dashboard.")


# STEP 3: DISPLAY MAIN MENU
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
    print("9. Menu Management")
    print("10. Exit")
    print("=======================================")



# PRODUCTS


def view_orders():
    orders = load_data(ORDERS_FILE)

    print("\n========== ALL CUSTOMER ORDERS ==========")

    if not orders:
        print("No orders found.")
        print("==========================================")
        return

    valid_orders = []

    for order in orders:
        # Skip repeated CSV header rows
        if order["order_id"].strip().lower() == "order_id":
            continue

        try:
            total = float(order["total"])
        except (ValueError, TypeError):
            print("Skipping invalid order record:", order)
            continue

        valid_orders.append(order)

        print(
            f"Order ID: {order['order_id']} | "
            f"Date: {order['date']} | "
            f"Product: {order['product_name']} | "
            f"Quantity: {order['quantity']} | "
            f"Total: ${total:.2f} | "
            f"Status: {order['status']}"
        )

    if not valid_orders:
        print("No valid orders found.")

    print("==========================================")




def add_product():
    product_id = get_text("Enter product ID (e.g. P006): ").upper()

    if find_product(load_data(MENU_FILE), product_id) is not None:
        print("Product ID already exists.")
        return

    name = get_text("Enter product name: ")
    category = get_text("Enter product category: ")
    price = get_positive_number("Enter product price: ")
    quantity = get_non_negative_int("Enter starting stock quantity: ")
    reorder_level = get_non_negative_int("Enter reorder level: ")

    try:
        create_product(product_id, name, category, price,
                       quantity, reorder_level)
        print("Product added successfully!")
    except ValueError as error:
        print("Error:", error)


def update_product():
    products = load_data(MENU_FILE)

    if not products:
        print("No products available to update.")
        return

    product_id = get_text("Enter the product ID to update: ").upper()

    product = find_product(products, product_id)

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

    choice = input("Select an option: ").strip()

    # Start with the current values and change only the one chosen.
    name = product["name"]
    category = product["category"]
    price = float(product["price"])

    if choice == "1":
        name = get_text("Enter the new product name: ")

    elif choice == "2":
        category = get_text("Enter the new category: ")

    elif choice == "3":
        price = get_positive_number("Enter the new price: ")

    else:
        print("Invalid option.")
        return

    try:
        update_product_details(product_id, name, category, price)
        print("Product updated successfully!")
    except ValueError as error:
        print("Error:", error)


# ------------------------------------------
# STEP 4: MANAGE ORDERS
# ------------------------------------------

def manage_orders():
    while True:
        print("\n========== ORDER MANAGEMENT ==========")
        print("1. Create New Order")
        print("2. View Orders")
        print("3. Return to Main Menu")
        print("======================================")

        choice = input("Select an option: ").strip()

        if choice == "1":
            create_order()

        elif choice == "2":
            view_orders()

        elif choice == "3":
            break

        else:
            print("Invalid option. Try again.")



def create_order():
    products = load_data(MENU_FILE)

    print("\n========== AVAILABLE PRODUCTS ==========")

    if not products:
        print("No products available.")
        return

    valid_products = []

    for product in products:
        # Skip repeated CSV header rows
        if product["product_id"].strip().lower() == "product_id":
            continue

        try:
            price = float(product["price"])
        except (ValueError, TypeError):
            continue

        valid_products.append(product)

        print(
            f"{product['product_id']} - "
            f"{product['name']} - "
            f"${price:.2f} - "
            f"{get_stock(product['product_id'])} in stock"
        )

    if not valid_products:
        print("No valid products available.")
        return

    product_id = get_text("Enter the product ID: ").upper()

    selected_product = find_product(valid_products, product_id)

    if selected_product is None:
        print("Product not found.")
        return

    if get_stock(product_id) <= 0:
        print("Sorry, this product is out of stock.")
        return

    quantity = get_positive_int("Enter quantity: ")

    try:
        order = save_new_order(product_id, quantity)
    except ValueError as error:
        print("Order error:", error)
        return

    print("\n========== ORDER SUMMARY ==========")
    print("Order ID:", order["order_id"])
    print("Product:", selected_product["name"])
    print("Quantity:", quantity)
    print("Total: $", order["total"])
    print("Order created successfully!")




def view_orders():
    orders = load_data(ORDERS_FILE)

    print("\n========== ALL CUSTOMER ORDERS ==========")

    if not orders:
        print("No orders found.")
        return

    valid_orders = []

    for order in orders:

        # Skip repeated CSV header rows
        if order["order_id"].strip().lower() == "order_id":
            continue

        try:
            total = float(order["total"])
        except (ValueError, TypeError):
            print("Skipping invalid order record:", order)
            continue

        valid_orders.append(order)

        print(
            f"Order ID: {order['order_id']} | "
            f"Date: {order['date']} | "
            f"Product: {order['product_name']} | "
            f"Quantity: {order['quantity']} | "
            f"Total: ${total:.2f} | "
            f"Status: {order['status']}"
        )

    if not valid_orders:
        print("No valid orders found.")

    print("==========================================")


# STEP 5: PROCESS PAYMENTS

def process_payment():
    pending_orders = get_pending_orders()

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

    order_id = get_text("\nEnter the order number: ").upper()

    selected_order = None

    for order in pending_orders:
        if order["order_id"] == order_id:
            selected_order = order
            break

    if selected_order is None:
        print("Order not found.")
        return

    print("\n========== PAYMENT DETAILS ==========")
    print("Order Number:", order_id)
    print("Customer Amount Due: ${:.2f}".format(
        float(selected_order["total"])))

    amount_paid = get_positive_number("Enter amount paid: $")

    try:
        order, total, change = pay_order(order_id, amount_paid, current_user)
    except ValueError as error:
        print(error)
        print("The order remains pending.")
        return

    print("\n========== PAYMENT RECEIPT ==========")
    print("Order Number:", order_id)
    print("Item:", order["quantity"], "x", order["product_name"])
    print("Amount Due: ${:.2f}".format(total))
    print("Amount Paid: ${:.2f}".format(amount_paid))
    print("Change: ${:.2f}".format(change))
    print("Cashier:", current_user)
    print("Payment successful!")
    print("=====================================")


# STEP 7: GENERATE SALES REPORTS

def generate_reports():
    # The reports menu lives in reports.py
    manage_reports()


# STEP 8: MAIN PROGRAM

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
    print("9. Menu Management")
    print("10. Exit")


# VIEW PRODUCTS


def view_products():

    products = load_data(MENU_FILE)

    print("\n========== AVAILABLE PRODUCTS ==========")

    if not products:
        print("No products found.")
        return

    for product in products:
        print("----------------------------------------")
        print(f"Product ID: {product['product_id']}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: ${float(product['price']):.2f}")

    print("----------------------------------------")


# STEP 9: MAIN PROGRAM

def main():
    global current_user

    # Staff login
    username = login()

    if not username:
        print("Login failed. Program closing.")
        return

    # Store the logged-in username
    current_user = username

    # Display dashboard
    display_dashboard()

    # Main menu loop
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
            manage_menu()

        elif choice == "10":
            print("\nThank you for using Anteiku!")
            print("Have a great day!")
            break

        else:
            print("\nInvalid option. Please select 1-10.")


# STEP 10: RUN THE PROGRAM

if __name__ == "__main__":
    main()
