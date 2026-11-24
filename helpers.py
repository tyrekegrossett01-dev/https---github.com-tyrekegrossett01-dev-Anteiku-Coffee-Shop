from datetime import datetime

# STEP 1: VALIDATE TEXT
def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


# STEP 2: VALIDATE POSITIVE NUMBERS
def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value > 0:
                return value

            print("Please enter a number greater than zero.")

        except ValueError:
            print("Invalid input. Please enter a number.")

# STEP 3: VALIDATE POSITIVE WHOLE NUMBERS
def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print("Please enter a whole number greater than zero.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")

# STEP 4: VALIDATE DATES
def get_date(prompt):
    while True:
        date_str = input(prompt).strip()

        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            return date_obj

        except ValueError:
            print("Invalid date format. Please enter a date in YYYY-MM-DD format.")