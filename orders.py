"""
orders.py - order and payment processing logic (Courtney).

Manages the cart (a list of dictionaries in storage.cart), checks stock,
takes payment, works out change, and records the finished sale.
Rule violations raise ValueError, which gui.py shows as a dialog.

What the cart looks like (one dictionary per product in the order):
    storage.cart = [
        {"name": "Latte",    "qty": 2, "price": 550.0},
        {"name": "Espresso", "qty": 1, "price": 350.0},
    ]

Functions in this file:
    quantity_in_cart(name) - how many of one product are already in the cart
    cart_lines()           - the cart as text lines for the screen
    order_total()          - the total cost of the cart
    add_to_cart(name, qty) - add a product (after checking stock)
    remove_line(index)     - take one line out of the cart
    checkout(amount_paid)  - take payment, reduce stock, save the sale
"""

import storage


def quantity_in_cart(name):
    """How many of this product are already in the cart."""
    count = 0
    for line in storage.cart:
        if line["name"] == name:
            count += line["qty"]  # same as: count = count + line["qty"]
    return count


def cart_lines():
    """Return the cart as a list of display strings for a listbox,
    e.g. "2x Latte  =  $1100.00"."""
    lines = []
    for line in storage.cart:
        line_total = line["qty"] * line["price"]
        lines.append(f"{line['qty']}x {line['name']}  =  ${line_total:.2f}")
    return lines


def order_total():
    """The total cost of everything currently in the cart."""
    total = 0.0
    for line in storage.cart:
        total += line["qty"] * line["price"]
    return total


def add_to_cart(name, qty):
    """Add qty of a product to the cart, checking there is enough stock."""
    # How many can still be sold = stock minus what is already in the cart.
    # Without subtracting the cart, someone could add 15 lattes, then 15
    # more, and sell 30 from a stock of 20.
    available = storage.menu_items[name]["stock"] - quantity_in_cart(name)
    if qty > available:
        raise ValueError(f"Only {available} x {name} available.")

    # If the item is already in the cart, just increase its quantity.
    # for ... else: the "else" belongs to the FOR loop. It only runs when
    # the loop finishes WITHOUT hitting "break" - i.e. the product was not
    # found in the cart, so we add it as a new line.
    for line in storage.cart:
        if line["name"] == name:
            line["qty"] += qty
            break
    else:
        storage.cart.append({"name": name, "qty": qty,
                             "price": storage.menu_items[name]["price"]})


def remove_line(index):
    """Remove one line from the cart by its row number."""
    storage.cart.pop(index)


def checkout(amount_paid):
    """Take payment for the cart. Returns (total, change) on success.

    Integration point: a successful payment reduces the stock of every
    product sold, saves the menu, and records the sale to sales.csv."""
    # --- 1. Check the rules FIRST, before changing anything. ---
    # A rejected payment must never reduce stock or record a sale.
    if len(storage.cart) == 0:
        raise ValueError("The cart is empty - add items first.")

    total = order_total()
    if amount_paid < total:
        # \n starts a new line, so the pop-up shows two lines.
        raise ValueError(
            f"The total is ${total:.2f} but only ${amount_paid:.2f} was given.\n"
            f"Still owed: ${total - amount_paid:.2f}")

    # --- 2. Everything is valid: work out the change. ---
    change = amount_paid - total

    # --- 3. Paying for the order reduces the stock of each product. ---
    for line in storage.cart:
        storage.menu_items[line["name"]]["stock"] -= line["qty"]
    storage.save_menu()

    # --- 4. Record the sale permanently in sales.csv. ---
    storage.append_sale(storage.cart, total, amount_paid, change)

    # --- 5. Empty the cart ready for the next customer. ---
    storage.cart.clear()

    # Return two values at once (a tuple). The GUI receives them with:
    #     total, change = orders.checkout(amount_paid)
    return total, change
