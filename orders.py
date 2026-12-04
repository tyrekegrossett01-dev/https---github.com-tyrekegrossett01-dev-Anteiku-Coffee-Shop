from data_store import load_data, append_data
from helpers import get_text, get_positive_int
from inventory import get_stock, deduct_stock


MENU_FILE = "menu.csv"
ORDERS_FILE = "orders.csv"

ORDER_FIELDS = [
    "order_id",
    "customer_name",
    "product_id",
    "product_name",
    "quantity",
    "unit_price",
    "total",
    "date",
    "status"
]



# GENERATE ORDER ID

def generate_order_id():

    orders = load_data(ORDERS_FILE)

    if not orders:
        return "ORD001"

    highest_number = 0

    for order in orders:
        order_id = order["order_id"]

        try:
            number = int(order_id.replace("ORD", ""))

            if number > highest_number:
                highest_number = number

        except ValueError:
            continue

    return f"ORD{highest_number + 1:03d}"



# VIEW AVAILABLE PRODUCTS

def display_available_products():

    products = load_data(MENU_FILE)

    print("\n========== AVAILABLE PRODUCTS ==========")

    if not products:
        print("No products available.")
        return

    for product in products:

        stock = get_stock(product["product_id"])

        print(
            f"ID: {product['product_id']} | "
            f"{product['name']} | "
            f"Price: ${float(product['price']):.2f} | "
            f"Stock: {stock}"
        )


# CREATE ORDER

def create_order():

    print("\n========== CREATE CUSTOMER ORDER ==========")

    products = load_data(MENU_FILE)

    if not products:
        print("No menu products available.")
        return

    customer_name = get_text(
        "Enter customer name (B to go back): "
    )

    if customer_name.upper() == "B":
        return

    display_available_products()

    product_id = get_text(
        "\nEnter Product ID (B to go back): "
    )

    if product_id.upper() == "B":
        return

    selected_product = None

    for product in products:

        if product["product_id"] == product_id:
            selected_product = product
            break

    if selected_product is None:
        print("Product not found.")
        return

    available_stock = get_stock(product_id)

    if available_stock <= 0:
        print("This product is currently out of stock.")
        return

    print(f"\nAvailable stock: {available_stock}")

    quantity = get_positive_int(
        "Enter quantity required: "
    )

    if quantity > available_stock:
        print("Insufficient stock. Order cannot be completed.")
        return

    unit_price = float(selected_product["price"])
    total = unit_price * quantity

    print("\n========== ORDER SUMMARY ==========")
    print(f"Customer: {customer_name}")
    print(f"Product: {selected_product['name']}")
    print(f"Quantity: {quantity}")
    print(f"Unit Price: ${unit_price:.2f}")
    print(f"Total: ${total:.2f}")

    confirm = input(
        "\nConfirm order? (Y/N): "
    ).strip().upper()

    if confirm != "Y":
        print("Order cancelled.")
        return

    # Deduct inventory only after confirmation.
    if not deduct_stock(product_id, quantity):
        print("Order could not be saved.")
        return

    from datetime import datetime

    order = {
        "order_id": generate_order_id(),
        "customer_name": customer_name,
        "product_id": product_id,
        "product_name": selected_product["name"],
        "quantity": str(quantity),
        "unit_price": f"{unit_price:.2f}",
        "total": f"{total:.2f}",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "status": "Pending"
    }

    append_data(
        ORDERS_FILE,
        order,
        fieldnames=ORDER_FIELDS
    )

    print("\nOrder created successfully!")
    print(f"Order ID: {order['order_id']}")


# VIEW ORDERS

def view_orders():

    orders = load_data(ORDERS_FILE)

    print("\n========== CUSTOMER ORDERS ==========")

    if not orders:
        print("No orders have been recorded.")
        return

    for order in orders:

        print("-" * 45)
        print(f"Order ID: {order['order_id']}")
        print(f"Customer: {order['customer_name']}")
        print(f"Product: {order['product_name']}")
        print(f"Quantity: {order['quantity']}")
        print(f"Total: ${float(order['total']):.2f}")
        print(f"Date: {order['date']}")
        print(f"Status: {order['status']}")

    print("-" * 45)



# MANAGE ORDERS MENU

def manage_orders():

    while True:

        print("\n========== ORDER MANAGEMENT ==========")
        print("1. Create Customer Order")
        print("2. View Orders")
        print("3. Back")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            create_order()

        elif choice == "2":
            view_orders()

        elif choice == "3":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")
