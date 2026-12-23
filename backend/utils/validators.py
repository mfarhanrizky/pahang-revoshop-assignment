import re
import math
from decimal import Decimal

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
)

ALLOWED_STATUSES = {
    "pending",
    "processing",
    "shipped",
    "delivered",
    "cancelled",
}


def is_valid_email(email):
    return isinstance(email, str) and EMAIL_PATTERN.fullmatch(email) is not None



def _validate_non_negative_number(value, field_name):
    if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
        raise ValueError(f"{field_name} must be a valid number!")

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{field_name} must be a finite number!")

    if isinstance(value, Decimal) and not value.is_finite():
        raise ValueError(f"{field_name} must be a finite number!")

    decimal_value = Decimal(str(value))

    if decimal_value < 0:
        raise ValueError(f"{field_name} cannot be negative!")

    if decimal_value.as_tuple().exponent < -2:
        raise ValueError(
            f"{field_name} cannot have more than 2 decimal places!"
        )

    max_value = Decimal("9999999999.99")

    if decimal_value > max_value:
        raise ValueError(f"{field_name} exceeds the maximum value!")

    return value



def validate_name(name):
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        raise ValueError("Name must be filled!")
    if len(clean_name) > 150:
        raise ValueError("Name too long!")
    
    return clean_name


def validate_description(description):
    if description is None:
        return None

    if not isinstance(description, str):
        raise ValueError("Description must be a string!")

    return description.strip()


def validate_price(price):
    return _validate_non_negative_number(price, "Price")


def validate_total_price(total_price):
    return _validate_non_negative_number(total_price, "Total price")


def validate_unit_price(unit_price):
    return _validate_non_negative_number(unit_price, "Unit price")
    

def validate_stock(stock):
    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        raise ValueError("Stock must be a non-negative integer!")
    
    return stock


def validate_quantity(quantity):
    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        raise ValueError("Quantity must be greater than zero!")
    
    return quantity


def validate_email(email):
    clean_email = email.strip().lower() if isinstance(email, str) else ""
    if not clean_email:
        raise ValueError("Email must be filled!")
    if len(clean_email) > 255:
        raise ValueError("Email length too long!")
    if not is_valid_email(clean_email):
        raise ValueError("Email format is not valid!")
    
    return clean_email


def validate_status(status):
    clean_status = status.strip().lower() if isinstance(status, str) else ""
    if not clean_status:
        raise ValueError("Status is not valid!")
    if clean_status not in ALLOWED_STATUSES:
        raise ValueError("Status not allowed!")
    
    return clean_status