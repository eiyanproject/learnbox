# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Return three times `n`. Example: `triple(4)` returns `12`.
# Uses: `def`, `return`
def triple(n):
    return n * 3


# Drill 2: Return the distance round a rectangle: twice the width plus twice the height. Example: `perimeter(3, 4)` returns `14`.
# Uses: two parameters
def perimeter(width, height):
    return 2 * width + 2 * height


# Drill 3: Return `word` with `!` added to the end. Hand it back with `return`, not `print`. Example: `shout("hi")` returns `"hi!"`.
# Uses: `return`, `+` on text
def shout(word):
    return word + "!"


# Drill 4: Return `base` raised to `exponent`, where `exponent` is 2 when it is left out. Example: `power(3)` returns `9` and `power(2, 3)` returns `8`.
# Uses: a default value, `**`
def power(base, exponent=2):
    return base ** exponent


# Drill 5: Return the text `"<item> costs <price> yen"`. Example: `price_tag("tea", 300)` returns `"tea costs 300 yen"`.
# Uses: an f-string
def price_tag(item, price):
    return f"{item} costs {price} yen"


# Drill 6: Return two values: the whole hours in `minutes`, then the minutes left over. Example: `hours_and_minutes(135)` returns `(2, 15)`.
# Uses: `//`, `%`, returning two values
def hours_and_minutes(minutes):
    return minutes // 60, minutes % 60
