
# ============================================================
# ANTEIKU COFFEE SHOP MANAGEMENT SYSTEM
# File: helpers.py
# Description: Reusable Input Validation and Utility Functions
# ============================================================

from datetime import datetime
from decimal import Decimal, InvalidOperation


# ============================================================
# SECTION 1: TEXT INPUT VALIDATION
# ============================================================

def get_text(prompt, min_length=1, max_length=None):
    """
    Request and validate text input.

    Parameters:
        prompt (str): Message displayed to the user.
        min_length (int): Minimum permitted characters.
        max_length (int): Maximum permitted characters.

    Returns:
        str: Validated text.
    """

    while True:
        value = input(prompt).strip()

        if len(value) < min_length:
            print(
                f"Error: Input must contain at least "
                f"{min_length} character(s)."
            )
            continue

        if max_length is not None and len(value) > max_length:
            print(
                f"Error: Input cannot exceed "
                f"{max_length} characters."
            )
            continue

        return value


# ============================================================
# SECTION 2: POSITIVE NUMBER VALIDATION
# ============================================================

def get_positive_number(prompt, minimum=0.01, maximum=None):
    """
    Request a positive numerical value.

    Accepts whole numbers and decimal values.
    """

    while True:
        try:
            value = Decimal(input(prompt).strip())

            if not value.is_finite():
                print("Error: Enter a valid finite number.")
                continue

            if value < Decimal(str(minimum)):
                print(
                    f"Error: Value must be at least {minimum}."
                )
                continue

            if maximum is not None and value > Decimal(str(maximum)):
                print(
                    f"Error: Value cannot exceed {maximum}."
                )
                continue

            return float(value)

        except InvalidOperation:
            print("Error: Please enter a valid numerical value.")


# ============================================================
# SECTION 3: POSITIVE INTEGER VALIDATION
# ============================================================

def get_positive_int(prompt, minimum=1, maximum=None):
    """
    Request a positive whole number.
    """

    while True:
        try:
            value = int(input(prompt).strip())

            if value < minimum:
                print(
                    f"Error: Enter a whole number of at least "
                    f"{minimum}."
                )
                continue

            if maximum is not None and value > maximum:
                print(
                    f"Error: Value cannot exceed {maximum}."
                )
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid whole number.")


# ============================================================
# SECTION 4: NON-NEGATIVE NUMBER VALIDATION
# ============================================================

def get_non_negative_number(prompt):
    """
    Request a number that is zero or greater.
    """

    while True:
        try:
            value = Decimal(input(prompt).strip())

            if not value.is_finite() or value < 0:
                print("Error: Enter a valid number of zero or greater.")
                continue

            return float(value)

        except InvalidOperation:
            print("Error: Please enter a valid numerical value.")


# ============================================================
# SECTION 5: NON-NEGATIVE INTEGER VALIDATION
# ============================================================

def get_non_negative_int(prompt):
    """
    Request a whole number that is zero or greater.
    """

    while True:
        try:
            value = int(input(prompt).strip())

            if value < 0:
                print("Error: Value cannot be negative.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid whole number.")


# ============================================================
# SECTION 6: DATE VALIDATION
# ============================================================

def get_date(prompt, date_format="%Y-%m-%d"):
    """
    Request and validate a date.

    Default format: YYYY-MM-DD.
    """

    while True:
        date_value = input(prompt).strip()

        try:
            validated_date = datetime.strptime(
                date_value, date_format
            )

            # Reject dates that do not exactly match the format.
            if validated_date.strftime(date_format) != date_value:
                raise ValueError

            return date_value

        except ValueError:
            print(
                f"Error: Invalid date. "
                f"Use the format {date_format}."
            )


# ============================================================
# SECTION 7: YES/NO CONFIRMATION
# ============================================================

def get_confirmation(prompt):
    """
    Request a yes/no confirmation.

    Returns:
        True: If the user selects yes.
        False: If the user selects no.
    """

    while True:
        answer = input(prompt).strip().lower()

        if answer in ("yes", "y"):
            return True

        if answer in ("no", "n"):
            return False

        print("Invalid response. Please enter Yes or No.")


# ============================================================
# SECTION 8: MENU CHOICE VALIDATION
# ============================================================

def get_menu_choice(prompt, minimum, maximum):
    """
    Validate a menu selection within a specified range.
    """

    while True:
        try:
            choice = int(input(prompt).strip())

            if minimum <= choice <= maximum:
                return choice

            print(
                f"Invalid selection. Choose between "
                f"{minimum} and {maximum}."
            )

        except ValueError:
            print("Invalid selection. Enter a whole number.")


# ============================================================
# SECTION 9: CURRENCY FORMATTING
# ============================================================

def format_currency(amount, currency_symbol="$"):
    """
    Format a numerical amount as currency.

    Example:
        format_currency(1250.5) returns '$1,250.50'
    """

    try:
        value = Decimal(str(amount))

        if not value.is_finite():
            raise ValueError

        return f"{currency_symbol}{value:,.2f}"

    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("Invalid amount supplied for currency formatting.")


# ============================================================
# SECTION 10: PHONE NUMBER VALIDATION
# ============================================================

def get_phone_number(prompt):
    """
    Request a phone number containing digits.
    Allows spaces, hyphens and a leading plus sign.
    """

    while True:
        phone = input(prompt).strip()

        cleaned = phone.replace(" ", "").replace("-", "")

        if cleaned.startswith("+"):
            cleaned = cleaned[1:]

        if cleaned.isdigit() and 7 <= len(cleaned) <= 15:
            return phone

        print("Error: Enter a valid phone number (7-15 digits).")


# ============================================================
# END OF HELPERS MODULE
# ============================================================
