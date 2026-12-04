# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM

## A. Project Title

**Anteiku Coffee Shop Management System**

## B. Student Information

| Information | Details |
|---|---|
| Student 1 | Tyreke Grosset |
| Student 1 ID | [Insert student ID] |
| Student 2 | Courtney Welch |
| Student 2 ID | 2510621 |
| Course Code | CNS1001 |
| Institution | University of Technology, Jamaica |

## C. Problem Statement

Anteiku Coffee Shop requires an organised system to manage its daily business activities. Managing products, customer orders, payments, inventory and sales manually can lead to errors, inaccurate records, difficulty monitoring stock and delays when serving customers.

The purpose of this project is to develop a Coffee Shop Management System that helps staff manage these activities more efficiently. The system is intended to provide a centralised way to maintain menu information, record customer orders, process payments, monitor inventory and generate sales reports.

The system aims to improve accuracy, reduce manual work, maintain organised business records and make it easier for management to monitor the coffee shop's operations.

## D. Program Description: Features and Overall Flow

The Anteiku Coffee Shop Management System is designed to assist staff with the daily operations of a coffee shop.

Its main features include:

- **User Login:** Allows authorised staff to access the system using their login credentials.
- **Menu Management:** Allows staff to view, add, update and remove menu products.
- **Order Management:** Allows staff to record customer orders and calculate order totals.
- **Payment Processing:** Records customer payments and calculates change.
- **Inventory Management:** Tracks product quantities, allows stock updates and identifies low-stock products.
- **Sales Reports:** Displays sales information, revenue summaries and daily sales information.

**Overall system flow:**

1. Staff open the application.
2. Staff enter their username and password.
3. After successful login, the main menu is displayed.
4. Staff select the required management function.
5. The system processes the requested operation and updates the relevant records.
6. Staff can return to the main menu or exit the application.

The system has two interfaces that share the same logic and CSV files:

- **Window version (Tkinter):** the recommended version, with a login screen, dashboard, and separate windows for orders and payments, menu management, inventory and sales reports.
- **Terminal version:** a text menu that offers the same functions.

## E. Programming Concepts Used

The project uses several Python programming concepts.

**1. Functions**

Functions divide the program into smaller reusable sections. Examples include `load_data()`, `save_data()`, `manage_inventory()` and `manage_reports()`.

**2. Modules**

The system is organised into separate Python files. Each module handles a particular responsibility, making the application easier to maintain.

**3. File Handling**

CSV files are used to store information such as users, products, inventory, orders and sales.

**4. Lists and Dictionaries**

Lists are used to store collections of records, while dictionaries represent individual records using named fields.

**5. Conditional Statements**

`if`, `elif` and `else` statements allow the program to make decisions based on user selections and input.

**6. Loops**

`while` loops keep menus running until the user selects the Back or Exit option. `for` loops are used to process records.

**7. Exception Handling**

`try` and `except` statements handle invalid numerical input and prevent certain input errors from crashing the application.

**8. Input Validation**

Validation functions check that users enter acceptable values, such as positive quantities and valid prices.

**9. Data Persistence**

CSV files allow information to remain available after the program closes.

## F. How to Run the Program

**Software requirements:**
- Python 3.
- Visual Studio Code or another Python-compatible editor.
- A computer with access to the project folder.

**Steps to run:**

1. Extract the project folder if it is compressed.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Confirm that Python is installed.
5. Navigate to the project folder.
6. Run the application using:

```bash
python "CNS1001_Project2_Group#_project.py"
```

7. Enter `1` for the window version (recommended) or `2` for the terminal version.

All `.py` and `.csv` files must stay in the same folder.

**Default login accounts:**

| Username | Password   |
|----------|------------|
| admin    | admin123   |
| staff    | staff123   |
| Manager  | Anteiku123 |

## G. Required Libraries

| Library | Purpose |
|---|---|
| tkinter | Provides graphical user interface components, as required by the project plan. |
| csv | Reads and writes information stored in CSV files. |
| datetime | Handles dates and times for orders and sales records. |
| os | Checks whether data files exist and supports file handling. |
| math | Rejects non-numeric values such as `inf` and `nan` in the window version. |
| decimal | Validates currency amounts in the terminal version. |

All libraries are part of Python's standard library, so nothing needs to be installed with `pip`. On some Linux systems Tkinter must be installed separately (for example, `sudo apt install python3-tk`).

## H. Sample Inputs and Outputs

The screenshots below were taken while testing the window version of the application on Windows 11.

**1. Login screen**

![Login screen](screenshots/01a_login_screen.png)

*Valid username and password entered. The password is masked.*

**2. Main dashboard**

![Main dashboard](screenshots/02_dashboard.png)

*The dashboard opens after a successful login and shows the logged-in user.*

**3. Menu management**

![Menu management](screenshots/03_menu_management.png)

*Products are listed with their ID, category, price and current stock.*

**4. Adding a product**

![Adding a product](screenshots/05_add_product.png)

*Input: ID `116`, name `Iced Coffee`, category `Coffee`, price `500`, stock `20`, reorder level `5`. Output: *Product added successfully!**

**5. Updating a product**

![Updating a product](screenshots/06_update_product.png)

*Input: price for product 116 changed to `520`. Output: *Product updated successfully!**

**6. Customer order**

![Customer order](screenshots/09_customer_order.png)

*Input: product 103 (Cappuccino), quantity `2`. Output: order ORD001 saved, total $1000.00, status Pending.*

**7. Pending orders**

![Pending orders](screenshots/10_pending_orders.png)

*The Payments tab lists every order that has not yet been paid.*

**8. Payment confirmation**

![Payment confirmation](screenshots/12_payment_receipt.png)

*Input: `1500` paid for ORD001. Output: receipt showing an amount due of $1000.00 and change of $500.00.*

**9. All orders**

![All orders](screenshots/14_all_orders.png)

*After payment, every order shows the status Paid.*

**10. Inventory display**

![Inventory display](screenshots/15_inventory.png)

*Stock dropped after the sales. Cappuccino went from 20 to 18. Low items are highlighted in yellow and out-of-stock items in red.*

**11. Low-stock report**

![Low-stock report](screenshots/16_low_stock.png)

*With *Show low stock only* ticked, only Cheesecake (2 left, reorder level 3) is listed.*

**12. Restocking**

![Restocking](screenshots/17_restock.png)

*Input: `10` added to Cheesecake. Output: *Stock updated successfully. New quantity: 12**

**13. Daily sales report**

![Daily sales report](screenshots/18_daily_sales_report.png)

*Today's sales with the number of sales, items sold, total revenue ($3550.00) and best seller.*

## I. Manual Testing and Validation Table

The following test cases are based on the project testing plan.

| Test Case | Input | Expected Output | Actual Output | Result | Evidence |
|---|---|---|---|---|---|
| Valid login | Username `admin`, password `admin123` | Dashboard opens | Dashboard opened showing *Logged in as: admin* | Pass | [01a](screenshots/01a_login_screen.png), [02](screenshots/02_dashboard.png) |
| Wrong password | Username `admin`, password `wrongpass` | Error message; remains on login | *Invalid username or password. Attempts remaining: 2* and the login screen stayed open | Pass | [01c](screenshots/01c_wrong_password.png) |
| Empty login | Both fields blank | Error message; no crash | *Please enter a username and password.* and no crash | Pass | [01b](screenshots/01b_empty_login.png) |
| Invalid product price | Enter `abc` as the price | Error message; product not added | *Price must be a number.* and the product was not added | Pass | [04](screenshots/04_invalid_price.png) |
| Valid order | 2 x Cappuccino ($500 each), paid `1500` | Correct total and change; stock reduced; sale saved | Total $1000.00, change $500.00, stock 20 → 18, sale saved to `sales.csv` | Pass | [09](screenshots/09_customer_order.png), [12](screenshots/12_payment_receipt.png), [15](screenshots/15_inventory.png) |
| Zero quantity | Enter `0` | Error message; item not added | *Quantity must be greater than zero.* and no order was created | Pass | [07](screenshots/07_zero_quantity.png) |
| Quantity above stock | Request `999` Cappuccinos (20 in stock) | Order rejected; stock unchanged | *Not enough stock. Only 20 available.* and the stock stayed at 20 | Pass | [08](screenshots/08_quantity_above_stock.png) |
| Underpayment | `500` paid for a $1000.00 order | Payment rejected; order remains open | *Insufficient payment. Still owed: $500.00. The order remains pending.* | Pass | [11](screenshots/11_underpayment.png) |
| Exact payment | `350` paid for a $350.00 order | Payment accepted; change is $0.00 | Payment successful, change $0.00 | Pass | [13](screenshots/13_exact_payment.png) |
| Report with no sales | Date `2026-01-01` | No-sales message; no crash | *No sales recorded for this period.* and no crash | Pass | [19](screenshots/19_report_no_sales.png) |
| Update product | New price `520` for product 116 | Price updated and saved | *Product updated successfully!* and the price changed to $520.00 | Pass | [06](screenshots/06_update_product.png) |
| Low-stock alert | Cheesecake reduced to 2 (reorder level 3) | Item flagged as LOW | Shown as LOW with *LOW STOCK ALERT: 1 product(s) need restocking.* | Pass | [16](screenshots/16_low_stock.png) |
| Restock | Add `10` to Cheesecake | Stock increased | *Stock updated successfully. New quantity: 12* | Pass | [17](screenshots/17_restock.png) |

All 13 test cases passed. Testing was done on 4 December 2026 on Windows 11 (Python 3.13), using the window version of the program.

## J. Challenges and Lessons Learned

**Tyreke – Challenges and Lessons Learned**

One challenge encountered during development was organising the application into separate modules while ensuring that the functions could work together. Another challenge involved handling CSV data and correcting errors caused by incorrect imports and function arguments.

This project provided experience in Python programming, modular development, file handling, input validation and debugging. It also demonstrated the importance of testing each module before integrating it into the main application.

**Courtney – Challenges and Lessons Learned**

This project gave me expertise with Python programming, file management, input validation, modular development, and debugging. Additionally, it illustrated how crucial it is to test every module before incorporating it into the primary program.

## K. AI Assistance Disclosure and References

**AI Assistance Disclosure**

AI tools were used during the development process to assist with programming concepts, code explanations, debugging and suggestions for improving the system.

| AI Tool | Type of Assistance | How the Assistance Was Checked |
|---|---|---|
| ChatGPT | Assistance with Python code, module development, explanations and debugging | Suggested code was reviewed, compared with project requirements and tested in the application. |
| Claude | Assistance with project planning and organisation, fixing bugs found during testing, running the test cases and capturing screenshots | The generated plan was reviewed against the assignment requirements. Bug fixes were reviewed and every test case was rerun after the fixes. |


**References**

- Python Software Foundation. Python Documentation. https://docs.python.org/3/
- Python Software Foundation. CSV File Reading and Writing. https://docs.python.org/3/library/csv.html
- Python Software Foundation. Tkinter Documentation. https://docs.python.org/3/library/tkinter.html
- OpenAI. ChatGPT. https://chatgpt.com/
- Anthropic. Claude. https://claude.ai/

## L. Declaration of Authorship

We declare that this project represents the work completed by the members of the group. Any external assistance, including AI assistance, has been acknowledged in this document.

We confirm that we understand the submitted work and are prepared to explain the functions and programming concepts used in the system.

Student 1: Tyreke Grosset

Signature: ______________________________

Date: __________________

Student 2: Courtney Welch

Signature: C.WELCH

Date: DECEMBER 4 2026

## M. Member Contribution Report

| Group Member | Contributions |
|---|---|
| Tyreke | User login and account-related functionality, validation, menu management, user and menu data, and interface-related development. |
| Courtney | Inventory management, order processing, payment processing, sales records and report generation. |
| Both Members | Project planning, integration, testing, debugging, documentation and preparation for the final presentation. |

Both members contributed to the development and completion of the Anteiku Coffee Shop Management System.