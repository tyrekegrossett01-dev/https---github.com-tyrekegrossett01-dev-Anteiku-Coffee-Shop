
# ==========================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: data_store.py
# Purpose: CSV Data Management
# ==========================================

import csv

def load_data(filename):
    records = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                records.append(row)

    except FileNotFoundError:
        print(f"{filename} was not found.")

    return records

def save_data(filename, fieldnames, records):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)


def append_data(filename, fieldnames, record):
    with open(filename, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file.tell() == 0:
            writer.writeheader()

        writer.writerow(record)