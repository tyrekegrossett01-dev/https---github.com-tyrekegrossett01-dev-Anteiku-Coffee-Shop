"""
CNS1001 Contemporary Programming - Project 2
Anteiku Coffee Shop Management System - program entry point.

Group members: Tyreke Grossett and Courtney Welch
    Written together - main.py, inventory.py, reports.py, data_store.py,
                       gui.py (Tyreke: dashboard design; Courtney: login,
                       orders/payments, menu, inventory and reports windows)
    Tyreke           - helpers.py, overall program design
    Courtney         - this entry point, starter data, README and tests

Run THIS file to start the program. It asks which version to open:
the window (tkinter) version or the terminal (text menu) version.
Both use the same logic and the same CSV files.

All the modules must stay together in the same folder:

    CNS1001_Project2_Group#_project.py   <- run this one
    gui.py         - window version: login, dashboard and every window
    main.py        - terminal version + the shared logic (login, products,
                     orders, payments)
    inventory.py   - stock levels, restocking, low-stock alerts
    reports.py     - sales reports and revenue
    data_store.py  - reading and writing the CSV files
    helpers.py     - input validation helpers (terminal version)

Python version: 3.8 or newer with tkinter. Only standard-library modules
are used (tkinter, csv, os, datetime, decimal, math).
"""

import main
import gui


def start():
    """Ask which version to run, then start it."""
    print("========== ANTEIKU COFFEE SHOP ==========")
    print("1. Window version (recommended)")
    print("2. Terminal version")

    while True:
        choice = input("Select an option (1 or 2): ").strip()

        if choice == "1":
            gui.run()
            break

        if choice == "2":
            main.main()
            break

        print("Invalid option. Please enter 1 or 2.")


# Only run the program when this file is started directly (not when imported).
if __name__ == "__main__":
    start()
