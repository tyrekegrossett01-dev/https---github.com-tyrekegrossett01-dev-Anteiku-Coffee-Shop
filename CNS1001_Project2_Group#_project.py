"""
CNS1001 Contemporary Programming - Project 2
Anteiku Coffee Shop Management System - program entry point.

Group members:
    Tyreke Grossett  - validation.py, storage.py (users/menu), accounts.py,
                       menu_manager.py, gui.py (all screens)
    Courtney Welsh   - storage.py (sales), orders.py, inventory.py,
                       reports.py, this entry point

Run THIS file to start the program. All the modules must stay together in
the same folder so they can import each other:

    CNS1001_Project2_Group#_project.py   <- run this one
    gui.py          - every tkinter window (the whole user interface)
    storage.py      - shared data + reading/writing the CSV files
    validation.py   - input validation helpers
    accounts.py     - login and user management logic
    menu_manager.py - menu and product management logic
    orders.py       - order and payment processing logic
    inventory.py    - inventory logic
    reports.py      - sales report logic

Python version: 3.12 (works on any Python 3.8+ with tkinter installed)
Only standard-library modules are used (tkinter, csv, os, datetime).
"""

import storage
import gui


def main():
    """Program entry point: load the saved menu, then show the login screen.
    From there gui.py takes over and keeps the program running until the
    user chooses to exit."""
    storage.load_menu()
    gui.open_login_window()


# Only run main() when this file is started directly (not when imported).
if __name__ == "__main__":
    main()
