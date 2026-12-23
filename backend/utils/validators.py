import re
import math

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


def _validate_non_negative_number(number):
    if isinstance(number, bool) or not isinstance(number, (int, float)):
        return False

    return math.isfinite(number) and number >= 0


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
    validate = _validate_non_negative_number(price)
    if not validate:
        raise ValueError("Price must be a non-negative number!")
    
    return price


def validate_total_price(total_price):
    validate = _validate_non_negative_number(total_price)
    if not validate:
        raise ValueError("Total price must be a non-negative number!")
    
    return total_price


def validate_unit_price(unit_price):
    validate = _validate_non_negative_number(unit_price)
    if not validate:
        raise ValueError("Unit price must be a non-negative number!")
    
    return unit_price
    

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