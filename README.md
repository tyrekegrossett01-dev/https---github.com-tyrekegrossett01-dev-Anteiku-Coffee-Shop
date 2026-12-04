# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM

## A. Project Title

**Anteiku Coffee Shop Management System**

## B. Student Information

| Information | Details |
|---|---|
| Student 1 | Tyreke [Insert surname] |
| Student 1 ID | [Insert student ID] |
| Student 2 | Courtney [Insert full name] |
| Student 2 ID | [Insert student ID] |
| Course Code | CNS1001 |
| Section | [Insert section] |
| Group Number | [Insert group number] |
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

*Implementation note: The current version being developed uses a terminal-based menu. The project plan specifies a Tkinter graphical interface, so the final interface must be checked and completed before submission.*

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
5. Navigate to the folder containing `main.py`.
6. Run the application using:

```bash
python main.py
```

**Python version:** Python 3.14.5 (confirm this against the version installed on the computer used for the final demonstration).

## G. Required Libraries

| Library | Purpose |
|---|---|
| tkinter | Provides graphical user interface components, as required by the project plan. |
| csv | Reads and writes information stored in CSV files. |
| datetime | Handles dates and times for orders and sales records. |
| os | Checks whether data files exist and supports file handling. |

The project also uses Python's built-in functionality for input validation, calculations and data processing.

*Note: The current terminal-based modules use `csv`, `os` and `datetime`. Tkinter should only be described as implemented after the graphical interface has actually been completed.*

## H. Sample Inputs and Outputs

Screenshots should be inserted in this section after testing the completed application.

Suggested screenshots:

1. Login screen.
2. Main dashboard or menu.
3. Menu management.
4. Adding or updating a product.
5. Customer order.
6. Payment confirmation.
7. Inventory display.
8. Low-stock report.
9. Daily sales report.

Each screenshot should have a short caption explaining what it demonstrates.

## I. Manual Testing and Validation Table

The following test cases are based on the project testing plan.

| Test Case | Input | Expected Output | Actual Output | Result |
|---|---|---|---|---|
| Valid login | Correct username and password | Dashboard opens | To be completed | Pending |
| Wrong password | Correct username, incorrect password | Error message; remains on login | To be completed | Pending |
| Empty login | Both fields blank | Error message; no crash | To be completed | Pending |
| Invalid product price | Enter `abc` as the price | Error message; product not added | To be completed | Pending |
| Valid order | Valid products, quantities and sufficient payment | Correct total and change; stock reduced; sale saved | To be completed | Pending |
| Zero quantity | Enter `0` | Error message; item not added | To be completed | Pending |
| Quantity above stock | Request more than available stock | Order rejected; stock unchanged | To be completed | Pending |
| Underpayment | Payment below the order total | Payment rejected; order remains open | To be completed | Pending |
| Exact payment | Payment equal to the order total | Payment accepted; change is $0.00 | To be completed | Pending |
| Report with no sales | Select a date with no recorded sales | No-sales message; no crash | To be completed | Pending |

Actual outputs and Pass/Fail results must be entered after each test is performed. Screenshots should be included as evidence.

## J. Challenges and Lessons Learned

**Tyreke – Challenges and Lessons Learned**

One challenge encountered during development was organising the application into separate modules while ensuring that the functions could work together. Another challenge involved handling CSV data and correcting errors caused by incorrect imports and function arguments.

This project provided experience in Python programming, modular development, file handling, input validation and debugging. It also demonstrated the importance of testing each module before integrating it into the main application.

**Courtney – Challenges and Lessons Learned**

[Insert Courtney's actual development challenges, the errors encountered and what was learned while developing the assigned sections.]

## K. AI Assistance Disclosure and References

**AI Assistance Disclosure**

AI tools were used during the development process to assist with programming concepts, code explanations, debugging and suggestions for improving the system.

| AI Tool | Type of Assistance | How the Assistance Was Checked |
|---|---|---|
| ChatGPT | Assistance with Python code, module development, explanations and debugging | Suggested code was reviewed, compared with project requirements and tested in the application. |
| Claude | Assistance with project planning and organisation | The generated plan was reviewed against the assignment requirements. |

All AI assistance used by both group members should be disclosed accurately. The group is responsible for understanding, checking and explaining all submitted code.

**References**

- Python Software Foundation. Python Documentation. https://docs.python.org/3/
- Python Software Foundation. CSV File Reading and Writing. https://docs.python.org/3/library/csv.html
- Python Software Foundation. Tkinter Documentation. https://docs.python.org/3/library/tkinter.html
- OpenAI. ChatGPT. https://chatgpt.com/
- Anthropic. Claude. https://claude.ai/

## L. Declaration of Authorship

We declare that this project represents the work completed by the members of the group. Any external assistance, including AI assistance, has been acknowledged in this document.

We confirm that we understand the submitted work and are prepared to explain the functions and programming concepts used in the system.

**Student 1: Tyreke [Insert surname]**

Signature: ______________________________

Date: __________________

**Student 2: Courtney [Insert full name]**

Signature: ______________________________

Date: __________________

## M. Member Contribution Report

| Group Member | Contributions |
|---|---|
| Tyreke | User login and account-related functionality, validation, menu management, user and menu data, and interface-related development. |
| Courtney | Inventory management, order processing, payment processing, sales records and report generation. |
| Both Members | Project planning, integration, testing, debugging, documentation and preparation for the final presentation. |

Both members contributed to the development and completion of the Anteiku Coffee Shop Management System.
