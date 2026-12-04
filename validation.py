from datetime import datetime


# VALIDATE TEXT

def get_text(prompt):

    while True:
        value = input(prompt).strip()

        if not value:
            print("Input cannot be empty. Please try again.")

        elif value.isdigit():
            print("Please enter valid text.")

        else:
            return value



# VALIDATE POSITIVE NUMBER


def get_positive_number(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Enter a number greater than zero.")

            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a number.")


# VALIDATE POSITIVE INTEGER


def get_positive_int(prompt):

    while True:
        try:
            value = int(input(prompt))

            if value <= 0:
                print("Enter a whole number greater than zero.")

            else:
                return value

        except ValueError:
            print("Invalid input. Enter a whole number.")


# VALIDATE NON-NEGATIVE INTEGER


def get_non_negative_int(prompt):

    while True:
        try:
            value = int(input(prompt))

            if value < 0:
                print("Enter zero or a positive whole number.")

            else:
                return value

        except ValueError:
            print("Invalid input. Enter a whole number.")



# VALIDATE NON-NEGATIVE NUMBER

def get_non_negative_number(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value < 0:
                print("Enter zero or a positive number.")

            else:
                return value

        except ValueError:
            print("Invalid input. Enter a number.")


# VALIDATE DATE


def get_date(prompt):

    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")



# VALIDATE YES OR NO

def get_confirmation(prompt):

    while True:
        value = input(prompt).strip().upper()

        if value in ("Y", "N"):
            return value

        print("Please enter Y or N.")


# VALIDATE MENU CHOICE

def get_menu_choice(prompt, minimum, maximum):

    while True:
        try:
            choice = int(input(prompt))

            if minimum <= choice <= maximum:
                return choice

            print(
                f"Please select a number between "
                f"{minimum} and {maximum}."
            )

        except ValueError:
            print("Invalid choice. Enter a number.")


# FORMAT CURRENCY

def format_currency(amount):

    return f"${float(amount):,.2f}"


# VALIDATE PHONE NUMBER

def get_phone_number(prompt):

    while True:
        phone = input(prompt).strip()

        cleaned_phone = phone.replace("+", "").replace("-", "").replace(" ", "")

        if cleaned_phone.isdigit() and 7 <= len(cleaned_phone) <= 15:
            return phone

        print("Enter a valid phone number.")
