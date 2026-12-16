class InsufficientFunds(Exception):
    pass


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:  # only this error; anything else still shows
        return None


def parse_age(text):
    # int() already raises ValueError for "abc" or "4.5"; we let it through
    # and add only the check int() cannot make.
    age = int(text)
    if not 0 <= age <= 150:
        raise ValueError(f"age must be 0 to 150, got {age}")
    return age


def total_valid_prices(items):
    total = 0.0
    skipped = 0
    for item in items:
        try:
            total += float(item)
        except ValueError:  # "abc" and "" cannot be converted: count, move on
            skipped += 1
    return round(total, 2), skipped


def withdraw(balance, amount):
    # Check everything before returning a new balance, so a bad request
    # changes nothing.
    if amount <= 0:
        raise ValueError(f"amount must be positive, got {amount}")
    if amount > balance:
        raise InsufficientFunds(f"cannot withdraw {amount} from {balance}")
    return balance - amount
