
# ==========================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: data_store.py
# Purpose: CSV Data Storage Functions
# ==========================================

import csv
import os

# Folder this file is in. Every CSV file is kept here, so the program finds
# its data no matter which folder it is started from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_path(filename):
    """Return the full path of a data file inside the project folder."""
    return os.path.join(BASE_DIR, filename)


# ------------------------------------------
# LOAD DATA
# ------------------------------------------

def load_data(filename):
    """Load data from a CSV file and return a list of dictionaries."""

    filename = get_path(filename)

    if not os.path.exists(filename):
        return []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# ------------------------------------------
# SAVE DATA
# ------------------------------------------

def save_data(filename, data, fieldnames=None):
    """Save a list of dictionaries to a CSV file."""

    filename = get_path(filename)

    if fieldnames is None:
        if data:
            fieldnames = list(data[0].keys())
        else:
            return

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)


# ------------------------------------------
# APPEND DATA
# ------------------------------------------

def append_data(filename, data, fieldnames=None):
    """Append one or more records to a CSV file."""

    filename = get_path(filename)

    if isinstance(data, dict):
        data = [data]

    if not data:
        return

    if fieldnames is None:
        fieldnames = list(data[0].keys())

    file_exists = os.path.exists(filename)

    write_header = (
        not file_exists or os.path.getsize(filename) == 0
    )

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if write_header:
            writer.writeheader()

        writer.writerows(data)
