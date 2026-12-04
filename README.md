# Anteiku Coffee Shop Management System

CNS1001 Contemporary Programming – Project 2

This program helps coffee shop staff run the shop. Staff can:

- log in
- add and change products on the menu
- take orders and payments
- keep track of stock
- see how much was sold

It is written in Python. Everything is saved in CSV files (simple spreadsheet
files), so nothing is lost when the program closes.

---

## Group members and work split

**Group members:** Tyreke Grossett and Courtney Welch

| File | Written by |
|---|---|
| `main.py`, `inventory.py`, `reports.py`, `data_store.py`, `gui.py` | Tyreke and Courtney |
| `helpers.py` | Tyreke |
| `CNS1001_Project2_Group#_project.py`, starter data, README, tests | Courtney |

- **Tyreke** came up with the program's design, wrote `helpers.py`, and
  designed the dashboard.
- **Courtney** wrote the stock checks, taking stock out when an order is paid,
  saving the time and cashier with each sale, the sale details in the reports,
  and the login screen and windows in `gui.py`. Courtney also wrote the start
  file, starter data, README and tests.

---

## How to run it

1. Install **Python 3.8 or newer**. Nothing else needs to be installed.
2. Keep all the files together in **one folder**.
3. Run this file:

   ```bash
   python "CNS1001_Project2_Group#_project.py"
   ```

4. Choose a version:
   - **1** = Window version (buttons and windows)
   - **2** = Terminal version (type numbers in a text menu)

5. Log in with:

   | Username | Password |
   |---|---|
   | `admin` | `Anteiku123` |

   You get **3 tries**. After 3 wrong tries, the program closes.

---

## What you can do

Both versions do the same things and save to the same files.

| Task | Window version | Terminal version |
|---|---|---|
| See products | **Menu Management** | Option **1** |
| Add a product | **Menu Management**: fill in the form, click *Add New Product* | Option **2** |
| Change a product | **Menu Management**: click a product, edit it, click *Update Selected* | Option **3** |
| Take an order | **Take Order / Payments** → *New Order* tab | Option **4** |
| Take a payment | **Take Order / Payments** → *Payments* tab | Option **5** |
| Check and add stock | **Inventory Management** | Option **6** |
| See sales | **Sales Reports** | Option **7** |
| See all orders | **Take Order / Payments** → *All Orders* tab | Option **8** |
| Leave | **Log Out** or **Exit** | Option **9** |

---

## How an order works

1. **Create the order.** Pick a product and how many.
   The program says no if there isn't enough stock.
   The order gets a number (`ORD001`, `ORD002`, …) and is marked **Pending**.

2. **Take the payment.** Pick the order and type how much the customer paid.
   - Paid too little → the program says how much is still owed, and the order
     stays Pending.
   - Paid enough → the program works out the change and prints a receipt.

3. **Everything updates by itself.** The items are taken out of stock, the
   order is marked **Paid**, and the sale is saved for the sales report.

---

## Stock levels

Every product has a **reorder level**, the number at which it should be
restocked.

| Stock | Status | Colour in the window version |
|---|---|---|
| 0 | OUT OF STOCK | Red |
| At or below the reorder level | LOW | Yellow |
| Above the reorder level | OK | No colour |

---

## Sales reports

- **Daily report:** all sales for one day, with the number of sales, total
  money made and average sale. Leave the date blank for today.
- **All sales:** the same, for every sale ever made.

If there are no sales for that day, the report says so.

---

## The files

### Code files

| File | What it does |
|---|---|
| `CNS1001_Project2_Group#_project.py` | **Start here.** Asks which version to open |
| `gui.py` | The window version (every screen and button) |
| `main.py` | The terminal version, plus the main rules for login, products, orders and payments |
| `inventory.py` | Stock: checking it, adding it, taking it away when something sells |
| `reports.py` | Sales reports |
| `data_store.py` | Reads and saves the CSV files |
| `helpers.py` | Checks what the user types in the terminal version |

Both versions use the **same rules** from `main.py`, `inventory.py` and
`reports.py`. Only the screens are different.

### Data files

| File | What it stores |
|---|---|
| `users.csv` | Staff usernames and passwords |
| `menu.csv` | Products: ID, name, category, price |
| `inventory.csv` | How many of each product are in stock, and its reorder level |
| `orders.csv` | Every order and whether it is Pending or Paid |
| `sales.csv` | Every payment: amount, change, date, time and who took it |

`orders.csv` and `sales.csv` are made automatically the first time they are
needed.

---

## What happens when someone types something wrong

The program **never crashes** on bad input. It explains the problem and
nothing is saved.

- **Window version:** a warning box pops up.
- **Terminal version:** an error message is shown and it asks again.

Examples: letters typed as a price, a negative quantity, ordering more than is
in stock, paying too little, or a date in the wrong format.

How it works in the code: when a rule is broken, the code raises a
`ValueError` with a friendly message. The screen catches it and shows it:

```python
try:
    order, total, change = shop.pay_order(order_id, amount_paid, current_user)
except ValueError as error:
    messagebox.showwarning("Payment problem", str(error))
```

---

## Tests

All tests were run with the starter data, and all passed.

### Window version (2026-12-04)

| Test | What we did | What should happen | Type | What happened | Result |
|---|---|---|---|---|---|
| Correct login | `admin` / `Anteiku123` | Dashboard opens | Valid | "Logged in as: admin" | Pass |
| 3 wrong passwords | `admin` / `bad` three times | Locked out | Invalid | "Attempts remaining: 2", then 1, then "Maximum login attempts reached" | Pass |
| Log out | Clicked Log Out | Back to login | Valid | Login screen opened | Pass |
| Letters as price | Price `abc` | Warning | Invalid | "Price must be a number." | Pass |
| Same product ID twice | Added `P007` twice | Warning | Invalid | "Product ID P007 already exists." | Pass |
| Change a price | Espresso → `375` | Shows $375.00 | Valid | "$375.00" | Pass |
| No product picked | Clicked Create Order | Warning | Empty | "Please select a product in the list first." | Pass |
| Too many ordered | 9 croissants, only 4 in stock | Warning | Boundary | "Not enough stock. Only 4 available." | Pass |
| Negative quantity | `-2` | Warning | Invalid | "Quantity must be greater than zero." | Pass |
| Paid too little | Total $750, paid $500 | Order stays Pending | Invalid | "Still owed: $250.00" | Pass |
| Paid too much | Total $750, paid $1000 | Change $250 | Valid | Change $250.00, stock 30 → 28 | Pass |
| Restock 0 | Added `0` | Warning | Boundary | "Quantity to add must be greater than zero." | Pass |
| Bad date | `2026-13-45` | Warning | Invalid | "Invalid date. Use YYYY-MM-DD…" | Pass |
| Day with no sales | `2020-01-01` | "No sales recorded." | Boundary | "No sales recorded." | Pass |

### Terminal version (2026-12-03)

| Test | What we did | What should happen | Type | What happened | Result |
|---|---|---|---|---|---|
| Correct login | `admin` / `Anteiku123` | Dashboard opens | Valid | "Login successful" | Pass |
| Wrong password | `wrong` / `wrong` | Error, 2 tries left | Invalid | "Attempts remaining: 2" | Pass |
| Letters as price | Price `abc` | Error, asks again | Invalid | "Please enter a valid numerical value." | Pass |
| Negative price | Price `-5` | Error, asks again | Invalid | "Value must be at least 0.01." | Pass |
| Negative quantity | `-3` | Error, asks again | Invalid | "Enter a whole number of at least 1." | Pass |
| Too many ordered | 9 croissants, only 4 in stock | Order refused | Boundary | "Not enough stock. Only 4 available." | Pass |
| Paid too little | Total $1200, paid $1000 | Order stays Pending | Invalid | "Still owed: $200.00" | Pass |
| Paid exactly | Total $1200, paid $1200 | Change $0.00 | Boundary | Change $0.00, stock 25 → 23 | Pass |
| Paid too much | Total $2250, paid $3000 | Change $750.00 | Valid | Change $750.00 | Pass |
| Low stock | 4 croissants, reorder level 5 | Shows LOW | Boundary | "4 units remaining - LOW" | Pass |
| Restock | Added 20 croissants | Stock 4 → 24 | Valid | "New quantity: 24" | Pass |
| Bad date | `2026-13-45` | Error | Invalid | "Invalid date. Use YYYY-MM-DD." | Pass |
| Today's report | Pressed Enter | Today's sales | Valid | 2 sales, $3450.00 | Pass |
| Wrong menu number | `99` | Error, menu again | Invalid | "Invalid option. Please select 1-9." | Pass |
