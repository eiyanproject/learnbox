apple_price = 0.45
apple_count = 12
bread_price = 2.35
bread_count = 2

# Each total is a formula, so it stays right if a price or count changes.
apples_total = apple_price * apple_count
bread_total = bread_price * bread_count
# Floats are close, not exact: 5.4 + 4.7 is 10.100000000000001, so round.
total = round(apples_total + bread_total, 2)

paid = 20.0
change = round(paid - total, 2)

eggs = 40
# // is "how many whole times does 6 fit", % is "what is left over".
boxes = eggs // 6
loose_eggs = eggs % 6
