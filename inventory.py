"""
inventory.py - inventory management logic (Courtney).

Stock lives with each product in storage.menu_items. Selling reduces it
(see orders.checkout); this module reports stock levels and restocks.

Functions in this file:
    stock_lines()          - every product's stock, flagged LOW / OUT OF STOCK
    restock(name, amount)  - add stock to a product and save the menu
"""

import storage

# A constant (CAPITAL letters = never changes while the program runs).
# To change the warning level later, change this one number.
LOW_STOCK_LEVEL = 5  # at or below this, a product is flagged for restocking


def stock_lines():
    """Return every product's stock as display strings, flagging low
    and out-of-stock products."""
    lines = []
    for name, info in storage.menu_items.items():
        # if / elif / else checks the conditions IN ORDER and runs only the
        # first one that is true. Zero is checked first - otherwise 0 would
        # also match "<= 5" and show LOW instead of OUT OF STOCK.
        if info["stock"] == 0:
            status = "  << OUT OF STOCK"
        elif info["stock"] <= LOW_STOCK_LEVEL:
            status = "  << LOW - restock soon"
        else:
            status = ""  # well stocked: no flag at all
        lines.append(f"{name}: {info['stock']} in stock{status}")
    return lines


def restock(name, amount):
    """Add the given amount to a product's stock and save the menu.
    Returns the new stock level."""
    storage.menu_items[name]["stock"] += amount
    storage.save_menu()  # save straight away so nothing is lost
    return storage.menu_items[name]["stock"]
