
import csv
import os
 
# LOAD DATA

def load_data(filename):

    if not os.path.exists(filename):
        return []

    try:
        with open(
            filename,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)
            return list(reader)

    except (OSError, csv.Error) as error:
        print(f"Error loading {filename}: {error}")
        return []



# SAVE DATA

def save_data(filename, data, fieldnames=None):

    if fieldnames is None:

        if data:
            fieldnames = list(data[0].keys())
        else:
            print("Cannot save empty data without field names.")
            return False

    try:
        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(data)

        return True

    except (OSError, csv.Error) as error:
        print(f"Error saving {filename}: {error}")
        return False

 
# APPEND DATA

def append_data(filename, data, fieldnames=None):

    if isinstance(data, dict):
        records = [data]
    else:
        records = data

    if not records:
        return False

    if fieldnames is None:
        fieldnames = list(records[0].keys())

    try:
        file_exists = (
            os.path.exists(filename)
            and os.path.getsize(filename) > 0
        )

        with open(
            filename,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            if not file_exists:
                writer.writeheader()

            writer.writerows(records)

        return True

    except (OSError, csv.Error) as error:
        print(f"Error appending to {filename}: {error}")
        return False


# ==========================================
# CHECK FILE
# ==========================================

def file_exists(filename):
    return os.path.exists(filename)
