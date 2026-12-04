
# ============================================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: data_store.py
# Description: CSV Data Storage and Management
# ============================================================

import csv
import os


# ============================================================
# SECTION 1: LOAD DATA
# ============================================================

def load_data(filename):
    """
    Load records from a CSV file.

    Returns a list of dictionaries.
    Returns an empty list if the file does not exist.
    """

    if not os.path.exists(filename):
        return []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


# ============================================================
# SECTION 2: SAVE DATA
# ============================================================

def save_data(filename, data, fieldnames=None):
    """
    Save records to a CSV file.

    Supports:
        save_data(filename, data)
        save_data(filename, fieldnames, data)
    """

    if isinstance(data, (list, tuple)) and data and all(
        isinstance(item, str) for item in data
    ):
        data, fieldnames = fieldnames, list(data)

    if fieldnames is None:
        if data:
            fieldnames = list(data[0].keys())
        else:
            return

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


# ============================================================
# SECTION 3: APPEND DATA
# ============================================================

def append_data(filename, data, records=None, fieldnames=None):
    """
    Append records to a CSV file.

    Supports:
        append_data(filename, records)
        append_data(filename, fieldnames, record)
        append_data(filename, records, fieldnames=fieldnames)
    """

    # Support the existing project call:
    # append_data(filename, fieldnames, new_product)

    if records is not None:
        fieldnames = data
        data = records

    if isinstance(data, dict):
        data = [data]

    elif isinstance(data, (list, tuple)) and data and all(
        isinstance(item, str) for item in data
    ):
        if fieldnames is None:
            raise ValueError("Record data is missing.")
        raise ValueError("Invalid append_data argument order.")

    if not data:
        return

    # Convert a single list/tuple record into a dictionary.
    if isinstance(data, (list, tuple)) and data and all(
        not isinstance(item, dict) for item in data
    ):
        if fieldnames is None:
            raise ValueError("Field names are required for list records.")

        data = [dict(zip(fieldnames, data))]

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


# ============================================================
# END OF DATA STORAGE MODULE
# ============================================================
