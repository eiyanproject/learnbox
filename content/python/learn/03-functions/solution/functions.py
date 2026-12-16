def square(n):
    # return, not print: the caller (and the test) needs the value itself.
    return n * n


def greet(name, greeting="Hello"):
    # The default makes greeting optional; an f-string puts both values in.
    return f"{greeting}, {name}!"


def bmi(weight_kg, height_m):
    # ** binds tighter than /, so no brackets are needed around height_m ** 2.
    return round(weight_kg / height_m**2, 1)


def split_bill(total, people):
    # The rounded share is what people really pay, so the leftover is worked
    # out from it, not from the exact total / people.
    share = round(total / people, 2)
    return share, round(total - share * people, 2)
