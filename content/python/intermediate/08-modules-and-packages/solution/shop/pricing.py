TAX_RATE = 0.11


def apply_discount(amount, percent):
    # Check first, so a bad percent never produces a price.
    if not 0 <= percent <= 100:
        raise ValueError(f"percent must be from 0 to 100, got {percent}")
    return amount * (100 - percent) / 100
