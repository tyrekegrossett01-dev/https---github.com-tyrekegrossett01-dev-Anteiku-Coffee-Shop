# =========================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: gui.py
# Window (tkinter) version of the program
# Owner: Tyreke (dashboard design, Phase 1 and 3), completed by Courtney
#
# The windows only read what the user typed and show the results.
# All the real work is done by the SAME functions the terminal version
# uses (main.py, inventory.py, reports.py), so both versions follow the
# same rules and save to the same CSV files.
#
# Run:  python gui.py
# =========================================

import math
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

import main as shop
import inventory
import reports
from data_store import load_data

# The username of whoever is logged in (saved with each sale).
current_user = ""

# Set when the user clicks Log Out, so the login screen opens again.
logged_out = False


# =========================================
# SMALL HELPERS
# =========================================

def read_number(entry, label, whole=False, allow_zero=False):
    """Read a number from an Entry box.

    Raises ValueError with a friendly message if it is not valid.
    """
    text = entry.get().strip()

    try:
        value = int(text) if whole else float(text)
    except ValueError:
        kind = "a whole number" if whole else "a number"
        raise ValueError(f"{label} must be {kind}.")

    # float() accepts "inf" and "nan", which are not real amounts.
    if not math.isfinite(value):
        raise ValueError(f"{label} must be a real number.")

    if allow_zero and value < 0:
        raise ValueError(f"{label} cannot be negative.")

    if not allow_zero and value <= 0:
        raise ValueError(f"{label} must be greater than zero.")

    return value


def make_table(parent, columns, widths):
    """Create a table (ttk.Treeview) with a scrollbar and return it."""
    frame = tk.Frame(parent)
    frame.pack(fill="both", expand=True, padx=10, pady=5)

    table = ttk.Treeview(frame, columns=columns, show="headings", height=8)

    for column, width in zip(columns, widths):
        table.heading(column, text=column)
        table.column(column, width=width, anchor="w")

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Colours used by the inventory status
    table.tag_configure("LOW", background="#ffe9b3")
    table.tag_configure("OUT OF STOCK", background="#ffc4c4")

    return table


def fill_table(table, rows, tags=None):
    """Replace everything in a table with the given rows."""
    table.delete(*table.get_children())

    for index, row in enumerate(rows):
        row_tags = (tags[index],) if tags else ()
        table.insert("", "end", values=row, tags=row_tags)


def selected_values(table, what):
    """Return the values of the selected row, or raise ValueError."""
    selection = table.selection()

    if not selection:
        raise ValueError(f"Please select {what} in the list first.")

    return table.item(selection[0], "values")


def labelled_entry(parent, text, row, width=22, show=None):
    """Put a label and an Entry box on one grid row; return the Entry."""
    tk.Label(parent, text=text).grid(row=row, column=0, sticky="w",
                                     padx=5, pady=3)
    entry = tk.Entry(parent, width=width, show=show)
    entry.grid(row=row, column=1, sticky="w", padx=5, pady=3)
    return entry


def product_rows():
    """Return the menu as table rows: ID, name, category, price, stock."""
    rows = []

    for product in load_data(shop.MENU_FILE):
        rows.append((
            product["product_id"],
            product["name"],
            product["category"],
            f"${float(product['price']):.2f}",
            inventory.get_stock(product["product_id"])
        ))

    return rows


# =========================================
# LOGIN
# =========================================

def open_login_window():
    """Show the login screen. Allows 3 attempts.

    Returns True if a user logged in, False if the window was closed
    or the attempts ran out.
    """
    global current_user

    result = {"logged_in": False, "attempts": 0}

    login_window = tk.Tk()
    login_window.title("Anteiku - Staff Login")
    login_window.geometry("340x230")
    login_window.resizable(False, False)

    tk.Label(
        login_window,
        text="ANTEIKU COFFEE SHOP",
        font=("Helvetica", 16, "bold")
    ).pack(pady=(20, 10))

    form = tk.Frame(login_window)
    form.pack()

    username_entry = labelled_entry(form, "Username:", 0)
    password_entry = labelled_entry(form, "Password:", 1, show="*")
    username_entry.focus()

    def login_clicked(event=None):
        global current_user

        username = username_entry.get().strip()
        password = password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning(
                "Login", "Please enter a username and password.",
                parent=login_window)
            return

        if shop.check_login(username, password):
            current_user = username
            result["logged_in"] = True
            login_window.destroy()
            return

        result["attempts"] += 1
        remaining = shop.MAX_LOGIN_ATTEMPTS - result["attempts"]

        if remaining == 0:
            messagebox.showerror(
                "Login",
                "Maximum login attempts reached. Access denied.",
                parent=login_window)
            login_window.destroy()
            return

        messagebox.showwarning(
            "Login",
            f"Invalid username or password.\nAttempts remaining: {remaining}",
            parent=login_window)
        password_entry.delete(0, "end")

    tk.Button(
        login_window, text="Log In", width=20, command=login_clicked
    ).pack(pady=15)

    # Pressing Enter also logs in
    login_window.bind("<Return>", login_clicked)

    login_window.mainloop()

    return result["logged_in"]


# =========================================
# DASHBOARD
# Owner: Tyreke (Phase 1 and 3)
# =========================================

def logout_clicked(main_window):
    """Log out and return to the login screen."""
    global current_user, logged_out

    current_user = ""
    logged_out = True
    main_window.destroy()


def open_main_window():
    """Display the main dashboard after successful login.

    Returns True if the user logged out (show the login screen again),
    or False if they chose Exit.
    """
    global logged_out
    logged_out = False

    main_window = tk.Tk()
    main_window.title("Anteiku Coffee Shop Management System")
    main_window.geometry("400x460")
    main_window.resizable(False, False)

    tk.Label(
        main_window,
        text="ANTEIKU COFFEE SHOP",
        font=("Helvetica", 18, "bold")
    ).pack(pady=(20, 5))

    tk.Label(
        main_window,
        text=f"Logged in as: {current_user}"
    ).pack(pady=(0, 20))

    tk.Button(
        main_window,
        text="Take Order / Payments",
        width=28,
        height=2,
        command=lambda: open_order_window(main_window)
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Menu Management",
        width=28,
        height=2,
        command=lambda: open_menu_window(main_window)
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Inventory Management",
        width=28,
        height=2,
        command=lambda: open_inventory_window(main_window)
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Sales Reports",
        width=28,
        height=2,
        command=lambda: open_report_window(main_window)
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Log Out",
        width=28,
        command=lambda: logout_clicked(main_window)
    ).pack(pady=(15, 5))

    tk.Button(
        main_window,
        text="Exit",
        width=28,
        command=main_window.destroy
    ).pack(pady=5)

    main_window.mainloop()

    return logged_out


# =========================================
# TAKE ORDER / PAYMENTS
# =========================================

def open_order_window(main_window):
    """Create orders, take payments and view all orders (3 tabs)."""
    window = tk.Toplevel(main_window)
    window.title("Anteiku - Orders and Payments")
    window.geometry("640x460")

    tabs = ttk.Notebook(window)
    tabs.pack(fill="both", expand=True, padx=5, pady=5)

    order_tab = tk.Frame(tabs)
    payment_tab = tk.Frame(tabs)
    all_orders_tab = tk.Frame(tabs)

    tabs.add(order_tab, text="New Order")
    tabs.add(payment_tab, text="Payments")
    tabs.add(all_orders_tab, text="All Orders")

    # ---------- Tab 1: New Order ----------
    tk.Label(order_tab, text="Select a product, enter a quantity, "
             "then click Create Order.").pack(pady=(10, 0))

    product_table = make_table(
        order_tab,
        ("ID", "Product", "Category", "Price", "In Stock"),
        (60, 180, 110, 90, 80))

    order_form = tk.Frame(order_tab)
    order_form.pack(pady=5)
    quantity_entry = labelled_entry(order_form, "Quantity:", 0, width=8)

    # ---------- Tab 2: Payments ----------
    tk.Label(payment_tab, text="Select a pending order, enter the amount "
             "paid, then click Process Payment.").pack(pady=(10, 0))

    pending_table = make_table(
        payment_tab,
        ("Order", "Product", "Quantity", "Total", "Date"),
        (80, 180, 80, 100, 100))

    payment_form = tk.Frame(payment_tab)
    payment_form.pack(pady=5)
    paid_entry = labelled_entry(payment_form, "Amount paid ($):", 0, width=12)

    # ---------- Tab 3: All Orders ----------
    all_orders_table = make_table(
        all_orders_tab,
        ("Order", "Date", "Product", "Quantity", "Total", "Status"),
        (70, 90, 170, 70, 90, 80))

    def refresh():
        """Reload every table from the CSV files."""
        fill_table(product_table, product_rows())

        fill_table(pending_table, [
            (o["order_id"], o["product_name"], o["quantity"],
             f"${float(o['total']):.2f}", o["date"])
            for o in shop.get_pending_orders()
        ])

        fill_table(all_orders_table, [
            (o["order_id"], o["date"], o["product_name"], o["quantity"],
             f"${float(o['total']):.2f}", o["status"])
            for o in load_data(shop.ORDERS_FILE)
        ])

    def create_order_clicked():
        try:
            product_id = selected_values(product_table, "a product")[0]
            quantity = read_number(quantity_entry, "Quantity", whole=True)
            order = shop.save_new_order(product_id, quantity)
        except ValueError as error:
            messagebox.showwarning("Order problem", str(error), parent=window)
            return

        messagebox.showinfo(
            "Order saved",
            f"Order Number: {order['order_id']}\n"
            f"{order['quantity']} x {order['product_name']}\n"
            f"Order Total: ${float(order['total']):.2f}\n"
            f"Payment Status: Pending",
            parent=window)

        quantity_entry.delete(0, "end")
        refresh()

    def pay_clicked():
        try:
            order_id = selected_values(pending_table, "an order")[0]
            amount_paid = read_number(paid_entry, "Amount paid")
            order, total, change = shop.pay_order(
                order_id, amount_paid, current_user)
        except ValueError as error:
            messagebox.showwarning(
                "Payment problem",
                f"{error}\nThe order remains pending.",
                parent=window)
            return

        messagebox.showinfo(
            "Payment receipt",
            f"Order Number: {order['order_id']}\n"
            f"Item: {order['quantity']} x {order['product_name']}\n"
            f"Amount Due: ${total:.2f}\n"
            f"Amount Paid: ${amount_paid:.2f}\n"
            f"Change: ${change:.2f}\n"
            f"Cashier: {current_user}\n\n"
            f"Payment successful!",
            parent=window)

        paid_entry.delete(0, "end")
        refresh()

    tk.Button(order_tab, text="Create Order", width=20,
              command=create_order_clicked).pack(pady=5)
    tk.Button(payment_tab, text="Process Payment", width=20,
              command=pay_clicked).pack(pady=5)

    refresh()


# =========================================
# MENU MANAGEMENT
# =========================================

def open_menu_window(main_window):
    """View, add and update products."""
    window = tk.Toplevel(main_window)
    window.title("Anteiku - Menu Management")
    window.geometry("620x520")

    tk.Label(window, text="Click a product to load it into the form.").pack(
        pady=(10, 0))

    table = make_table(
        window,
        ("ID", "Product", "Category", "Price", "In Stock"),
        (60, 180, 110, 90, 80))

    form = tk.Frame(window)
    form.pack(pady=5)

    id_entry = labelled_entry(form, "Product ID:", 0)
    name_entry = labelled_entry(form, "Name:", 1)
    category_entry = labelled_entry(form, "Category:", 2)
    price_entry = labelled_entry(form, "Price ($):", 3)
    stock_entry = labelled_entry(form, "Starting stock (new only):", 4)
    reorder_entry = labelled_entry(form, "Reorder level (new only):", 5)

    all_entries = [id_entry, name_entry, category_entry, price_entry,
                   stock_entry, reorder_entry]

    def clear_form():
        for entry in all_entries:
            entry.delete(0, "end")

    def refresh():
        fill_table(table, product_rows())

    def row_selected(event=None):
        """Copy the selected product into the form."""
        selection = table.selection()
        if not selection:
            return

        product_id, name, category, price, _stock = table.item(
            selection[0], "values")

        clear_form()
        id_entry.insert(0, product_id)
        name_entry.insert(0, name)
        category_entry.insert(0, category)
        price_entry.insert(0, price.replace("$", ""))

    def add_clicked():
        try:
            shop.create_product(
                id_entry.get(),
                name_entry.get(),
                category_entry.get(),
                read_number(price_entry, "Price"),
                read_number(stock_entry, "Starting stock",
                            whole=True, allow_zero=True),
                read_number(reorder_entry, "Reorder level",
                            whole=True, allow_zero=True))
        except ValueError as error:
            messagebox.showwarning("Add product", str(error), parent=window)
            return

        messagebox.showinfo("Add product", "Product added successfully!",
                            parent=window)
        clear_form()
        refresh()

    def update_clicked():
        try:
            product_id = selected_values(table, "a product")[0]
            shop.update_product_details(
                product_id,
                name_entry.get(),
                category_entry.get(),
                read_number(price_entry, "Price"))
        except ValueError as error:
            messagebox.showwarning("Update product", str(error),
                                   parent=window)
            return

        messagebox.showinfo("Update product",
                            "Product updated successfully!", parent=window)
        clear_form()
        refresh()

    table.bind("<<TreeviewSelect>>", row_selected)

    buttons = tk.Frame(window)
    buttons.pack(pady=10)

    tk.Button(buttons, text="Add New Product", width=16,
              command=add_clicked).pack(side="left", padx=5)
    tk.Button(buttons, text="Update Selected", width=16,
              command=update_clicked).pack(side="left", padx=5)
    tk.Button(buttons, text="Clear Form", width=16,
              command=clear_form).pack(side="left", padx=5)

    refresh()


# =========================================
# INVENTORY MANAGEMENT
# =========================================

def open_inventory_window(main_window):
    """View stock levels, see low-stock products and restock."""
    window = tk.Toplevel(main_window)
    window.title("Anteiku - Inventory Management")
    window.geometry("600x440")

    tk.Label(window, text="Yellow = LOW stock, Red = OUT OF STOCK").pack(
        pady=(10, 0))

    table = make_table(
        window,
        ("ID", "Product", "Quantity", "Reorder Level", "Status"),
        (60, 180, 80, 100, 110))

    low_only = tk.BooleanVar(value=False)
    alert_label = tk.Label(window, fg="#b00000")
    alert_label.pack()

    def refresh():
        stock = inventory.load_inventory()
        names = inventory.get_product_names()

        if low_only.get():
            stock = inventory.low_stock_items(stock)

        rows = []
        tags = []

        for product_id, details in stock.items():
            status = inventory.stock_status(details)
            rows.append((product_id, names.get(product_id, "Unknown"),
                         details["quantity"], details["reorder_level"],
                         status))
            tags.append(status)

        fill_table(table, rows, tags)

        low_count = len(inventory.low_stock_items(inventory.load_inventory()))
        if low_count:
            alert_label.config(
                text=f"LOW STOCK ALERT: {low_count} product(s) need restocking.")
        else:
            alert_label.config(text="No products currently require restocking.")

    tk.Checkbutton(window, text="Show low stock only", variable=low_only,
                   command=refresh).pack()

    form = tk.Frame(window)
    form.pack(pady=5)
    amount_entry = labelled_entry(form, "Quantity to add:", 0, width=8)

    def restock_clicked():
        try:
            product_id = selected_values(table, "a product")[0]
            amount = read_number(amount_entry, "Quantity to add", whole=True)
            new_quantity = inventory.restock(
                inventory.load_inventory(), product_id, amount)
        except ValueError as error:
            messagebox.showwarning("Restock", str(error), parent=window)
            return

        messagebox.showinfo(
            "Restock",
            f"Stock updated successfully.\nNew quantity: {new_quantity}",
            parent=window)
        amount_entry.delete(0, "end")
        refresh()

    tk.Button(window, text="Restock Selected Product", width=24,
              command=restock_clicked).pack(pady=5)

    refresh()


# =========================================
# SALES REPORTS
# =========================================

def open_report_window(main_window):
    """Show the daily sales report or all sales in a text box."""
    window = tk.Toplevel(main_window)
    window.title("Anteiku - Sales Reports")
    window.geometry("520x520")

    form = tk.Frame(window)
    form.pack(pady=10)
    date_entry = labelled_entry(form, "Date (YYYY-MM-DD, blank = today):",
                                0, width=14)

    text_frame = tk.Frame(window)
    text_frame.pack(fill="both", expand=True, padx=10, pady=5)

    report_box = tk.Text(text_frame, wrap="word", font=("Courier", 10))
    scrollbar = ttk.Scrollbar(text_frame, orient="vertical",
                              command=report_box.yview)
    report_box.configure(yscrollcommand=scrollbar.set)
    report_box.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def show(text):
        """Put the report in the text box (read-only for the user)."""
        report_box.config(state="normal")
        report_box.delete("1.0", "end")
        report_box.insert("1.0", text)
        report_box.config(state="disabled")

    def daily_clicked():
        typed = date_entry.get().strip()

        if typed == "":
            report_date = date.today().strftime("%Y-%m-%d")
        else:
            try:
                report_date = datetime.strptime(
                    typed, "%Y-%m-%d").strftime("%Y-%m-%d")
            except ValueError:
                messagebox.showwarning(
                    "Sales report",
                    "Invalid date. Use YYYY-MM-DD, e.g. 2026-12-01,\n"
                    "or leave it blank for today.",
                    parent=window)
                return

        sales = reports.get_daily_sales(reports.load_sales(), report_date)
        show(reports.build_report_text(
            sales, f"DAILY SALES REPORT FOR {report_date}"))

    def all_clicked():
        show(reports.build_report_text(
            reports.load_sales(), "ANTEIKU SALES REPORT (ALL SALES)"))

    buttons = tk.Frame(window)
    buttons.pack(pady=(0, 10))

    tk.Button(buttons, text="Daily Report", width=16,
              command=daily_clicked).pack(side="left", padx=5)
    tk.Button(buttons, text="All Sales", width=16,
              command=all_clicked).pack(side="left", padx=5)

    daily_clicked()  # show today's report straight away


# =========================================
# START THE WINDOW VERSION
# =========================================

def run():
    """Show the login screen, then the dashboard.
    Logging out goes back to the login screen; Exit ends the program."""
    while True:
        if not open_login_window():
            break

        if not open_main_window():
            break


if __name__ == "__main__":
    run()
