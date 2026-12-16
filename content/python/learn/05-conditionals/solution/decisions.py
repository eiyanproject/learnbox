def grade(score):
    # Highest band first: a score of 95 also passes ">= 80", so the order
    # of the checks is what makes it an A.
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"


def is_leap_year(year):
    # Divides by 4, and is either not a century or a century divisible by 400.
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def ticket_price(age, weekend):
    # Special cases first, each returning at once, so the last line only
    # has to handle the 13 to 64 price.
    if age < 3 or age >= 65:
        return 0
    if age <= 12:
        return 8
    return 18 if weekend else 15


def describe_number(n):
    if n == 0:
        return "zero"
    # Two separate questions, answered one after the other.
    sign = "positive" if n > 0 else "negative"
    parity = "even" if n % 2 == 0 else "odd"
    return f"{sign} {parity}"
