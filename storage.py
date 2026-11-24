"""
storage.py - shared data and all file handling (Tyreke: users/menu, Courtney: sales).

>>> TYREKE: replace the lines marked "TYREKE'S PART GOES HERE" with your
>>> Step 1.2 code (docstring body, imports, BASE_DIR, USERS_FILE, MENU_FILE,
>>> menu_items, cart, current_user, load_users, save_users, load_menu,
>>> save_menu). Keep Courtney's three additions where they are.
"""

# ---- TYREKE'S PART GOES HERE: import csv / import os ----

from datetime import datetime  # Courtney: used to timestamp each sale

# ---- TYREKE'S PART GOES HERE: BASE_DIR, USERS_FILE, MENU_FILE ----

SALES_FILE = os.path.join(BASE_DIR, "sales.csv")  # Courtney: sales record

# ---- TYREKE'S PART GOES HERE: menu_items, cart, current_user,
# ----   load_users(), save_users(), load_menu(), save_menu() ----


# ---------------------------------------------------------------------------
# Sales  (Courtney)
#
# Every finished order becomes ONE row in sales.csv, for example:
#   date,       time,     cashier, items,                  total,   paid,    change
#   2026-12-01, 10:42:17, admin,   2x Latte; 1x Espresso,  1450.00, 1500.00, 50.00
#
# append_sale() writes a row (called by orders.checkout).
# load_sales()  reads every row back (called by reports.build_report).
# ---------------------------------------------------------------------------
def append_sale(order_lines, total, amount_paid, change):
    """Append one completed sale to sales.csv.
    order_lines is the cart (a list of dictionaries)."""
    # Check BEFORE opening: opening in "a" (append) mode creates the file,
    # so afterwards we could no longer tell whether it needs a header row.
    file_exists = os.path.exists(SALES_FILE)

    # "a" = append: new rows go on the end and old sales are kept.
    # ("w" would wipe every previous sale.)
    with open(SALES_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # Brand-new file: write the column names first.
        if not file_exists:
            writer.writerow(["date", "time", "cashier", "items",
                             "total", "paid", "change"])

        # Describe the order as "2x Latte; 1x Espresso".
        # "; ".join(...) glues the pieces together with "; " between them.
        summary = "; ".join(f"{line['qty']}x {line['name']}"
                            for line in order_lines)

        # Stamp the sale with the current date and time.
        now = datetime.now()
        writer.writerow([now.strftime("%Y-%m-%d"),     # e.g. 2026-12-01
                         now.strftime("%H:%M:%S"),     # e.g. 10:42:17
                         current_user["username"],     # who made the sale
                         summary,
                         f"{total:.2f}",               # money to 2 decimals
                         f"{amount_paid:.2f}",
                         f"{change:.2f}"])


def load_sales():
    """Read every sale from sales.csv into a list of dictionaries."""
    sales = []
    try:
        with open(SALES_FILE, "r", newline="", encoding="utf-8") as f:
            # DictReader uses the header row as keys, so each sale can be
            # read as sale["total"] instead of the harder-to-read row[4].
            reader = csv.DictReader(f)
            for row in reader:
                sales.append(row)
    except FileNotFoundError:
        pass  # No sales recorded yet - that is fine, return an empty list.
    return sales
