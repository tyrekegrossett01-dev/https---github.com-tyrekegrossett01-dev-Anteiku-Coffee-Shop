# Anteiku Coffee Shop Management System

CNS1001 Contemporary Programming – Project 2

A desktop app for coffee shop staff. They log in, manage the menu, take orders
and payments, track stock, and view daily sales reports. It is written in
Python with a tkinter interface, and all data is saved to CSV files.

---

## How to run

1. Install Python 3.12 (any Python 3.8+ with tkinter works).
2. Keep all the `.py` files together in one folder.
3. Run the project file:

   ```bash
   python "CNS1001_Project2_Group#_project.py"
   ```

4. Log in with a saved account (see `users.csv`). If `users.csv` is missing, it
   is created with the default account `admin` / `admin123`.

Only standard-library modules are used: `tkinter`, `csv`, `os`, `datetime`.
Nothing needs installing.

---

## How the code is organised

The program is split into **screens** (one file) and **logic** (several files).
The screens never do the real work. They read what the user typed, call a logic
function, and show the result.

```
CNS1001_Project2_Group#_project.py   <- run this: main() starts everything
        │
        ▼
     gui.py              every window and button (the user interface)
        │  calls
        ▼
  ┌──────────────┬──────────────┬──────────────┬──────────────┐
  accounts.py   menu_manager.py  orders.py    inventory.py   reports.py
  (login)       (products)       (cart, pay)  (stock)        (daily report)
  └──────────────┴──────┬───────┴──────────────┴──────────────┘
                        │  all read/write data through
                        ▼
                    storage.py   ──►  users.csv, menu.csv, sales.csv
                        ▲
                 validation.py   (checks every typed value first)
```

| File | What it does | Owner |
|---|---|---|
| `CNS1001_Project2_Group#_project.py` | `main()`: loads the menu, opens the login screen | Courtney |
| `gui.py` | Every tkinter window: login, main menu, menu, orders, inventory, reports | Tyreke |
| `validation.py` | Checks typed text and numbers; raises `ValueError` with a friendly message | Tyreke |
| `storage.py` | Shared data (`menu_items`, `cart`, `current_user`) and all CSV reading/writing | Tyreke (users/menu), Courtney (sales) |
| `accounts.py` | Check login, create account, log out | Tyreke |
| `menu_manager.py` | Add, update, remove products | Tyreke |
| `orders.py` | Cart, stock check, checkout, change, record the sale | Courtney |
| `inventory.py` | Stock levels, LOW / OUT OF STOCK flags, restock | Courtney |
| `reports.py` | Check the report date, build the daily sales report | Courtney |

---

## The main pattern: errors become pop-ups

Every rule in the program works the same way:

1. A logic function finds a problem (empty cart, not enough stock, underpayment,
   bad date) and **raises** `ValueError("friendly message")`.
2. The button handler in `gui.py` wraps the call in `try / except ValueError`.
3. The message is shown in a warning pop-up, and the program keeps running.

So bad input can never crash the program.

```python
# gui.py (button handler)
try:
    total, change = orders.checkout(amount_paid)
except ValueError as error:
    messagebox.showwarning("Payment problem", str(error))
    return
```

---

## The data

### In memory (`storage.py`)

| Name | Type | Example |
|---|---|---|
| `menu_items` | dictionary: product name → price and stock | `{"Latte": {"price": 550.0, "stock": 20}}` |
| `cart` | list of dictionaries, one per order line | `[{"name": "Latte", "qty": 2, "price": 550.0}]` |
| `current_user` | dictionary | `{"username": "admin"}` |

### On disk (CSV files, same folder as the program)

| File | Columns | Written when |
|---|---|---|
| `users.csv` | `username, password` | an account is created |
| `menu.csv` | `name, price, stock` | a product is added, updated, removed, sold or restocked |
| `sales.csv` | `date, time, cashier, items, total, paid, change` | a payment is accepted |

If `menu.csv` is missing, a starter menu of 5 products is created.
`sales.csv` is created on the first sale.

---

## What happens step by step

### 1. Start-up
`main()` calls `storage.load_menu()` to read `menu.csv` into `menu_items`, then
`gui.open_login_window()`.

### 2. Login
The username and password are checked by `accounts.check_login()` against
`users.csv`. On success, `current_user` is set and the main menu opens.
The main menu's `mainloop()` keeps the program running until **Exit**.

### 3. Menu management
Staff add, update or remove products. Each change goes through
`menu_manager.py` and is saved straight away with `storage.save_menu()`.

### 4. Taking an order (`orders.py`)
1. **Add to cart:** `add_to_cart(name, qty)` works out
   `available = stock − quantity already in the cart`. If `qty` is more than
   that, it raises `"Only N x Product available."`. If the product is already in
   the cart, its quantity goes up; otherwise a new line is added.
2. **Running total:** `order_total()` adds up `qty × price` for every line.
3. **Checkout:** `checkout(amount_paid)` checks the rules **before** changing
   anything:
   - empty cart → error
   - paid less than the total → error showing how much is still owed
   - otherwise: change = paid − total, stock goes down for each product,
     `menu.csv` is saved, the sale is written to `sales.csv`, and the cart is
     emptied. It returns `(total, change)`.

### 5. Inventory (`inventory.py`)
`stock_lines()` lists every product with a flag:

| Stock | Shown as |
|---|---|
| 0 | `<< OUT OF STOCK` |
| 1 to 5 (`LOW_STOCK_LEVEL`) | `<< LOW - restock soon` |
| more than 5 | no flag |

`restock(name, amount)` adds stock and saves the menu.

### 6. Sales report (`reports.py`)
1. `resolve_report_date(typed)`: blank means today. Otherwise the date must be
   `YYYY-MM-DD`, or a friendly error is raised.
2. `build_report(date)` reads `sales.csv`, keeps that day's sales, and lists
   each one with the time, cashier, items, total, amount paid and change.
   It ends with the number of sales, total revenue and average sale.
   If there are no sales, it says so (which also avoids dividing by zero).

Example:

```
SALES REPORT FOR 2026-12-01
================================================

1. 10:42:17  by admin
   2x Latte
   Total: $1100.00   Paid: $1500.00   Change: $400.00

================================================
Number of sales: 1
Total revenue:   $1100.00
Average sale:    $1100.00
```

### 7. Log out / Exit
**Log Out** clears `current_user` and returns to the login screen.
**Exit** closes the program.

---

## Planned tests

Fill in the actual output and Pass/Fail after running each test in the app.

| Test | Input | Expected | Type | Actual | Pass/Fail |
|---|---|---|---|---|---|
| Valid login | correct username / password | Main menu opens | Valid | | |
| Letters as price | Price `abc` | "Price must be a number" warning | Invalid | | |
| Negative quantity | Quantity `-3` | "must be at least 1" warning | Invalid | | |
| Empty product name | Name left blank | "cannot be empty" warning | Empty | | |
| Exact payment | Pay exactly the total | Accepted, change $0.00 | Boundary | | |
| Underpayment | Pay less than total | Warning, sale not saved | Invalid | | |
| More than stock | Stock 5, quantity 6 | "Only 5 available" warning | Boundary | | |
