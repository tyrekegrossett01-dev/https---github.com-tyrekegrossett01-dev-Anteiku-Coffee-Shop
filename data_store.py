import csv
import os

# Folder this file is in. Every CSV file is kept here, so the program finds
# its data no matter which folder it is started from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def get_path(filename):
    """Return the full path of a data file inside the project folder."""
    return os.path.join(BASE_DIR, filename)


# SECTION 1: LOAD DATA

def load_data(filename):
    """
    Load records from a CSV file.

    Returns a list of dictionaries.
    Returns an empty list if the file does not exist.
    """

    filename = get_path(filename)

    if not os.path.exists(filename):
        return []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)



# SECTION 2: SAVE DATA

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



# SECTION 3: APPEND DATA

def append_data(filename, data, records=None, fieldnames=None):
    """
    Append records to a CSV file.

    Supported formats:
        append_data(filename, records)
        append_data(filename, fieldnames, record)
        append_data(filename, records, fieldnames=fieldnames)
    """

    filename = get_path(filename)

    # Support: append_data(filename, fieldnames, record)
    if records is not None:
        fieldnames = data
        data = records

    # Convert a single dictionary into a list
    if isinstance(data, dict):
        data = [data]

    # Convert a single list/tuple record into a dictionary
    elif isinstance(data, (list, tuple)) and data:
        if all(not isinstance(item, (dict, list, tuple)) for item in data):
            if fieldnames is None:
                raise ValueError("Field names are required for list records.")

            data = [dict(zip(fieldnames, data))]

    if not data:
        return

    # If fieldnames were not supplied, get them from the records
    if fieldnames is None:
        fieldnames = list(data[0].keys())

    file_exists = os.path.exists(filename)

    write_header = (
        not file_exists or os.path.getsize(filename) == 0
    )

    # Make sure the new row starts on its own line, even if the file
    # was saved without a newline at the end.
    if not write_header:
        with open(filename, "rb") as existing:
            existing.seek(-1, os.SEEK_END)
            needs_newline = existing.read(1) not in (b"\n", b"\r")
    else:
        needs_newline = False

    with open(filename, "a", newline="", encoding="utf-8") as file:
        if needs_newline:
            file.write("\r\n")

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if write_header:
            writer.writeheader()

        writer.writerows(data)

