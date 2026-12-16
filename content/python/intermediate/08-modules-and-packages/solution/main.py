from shop import Cart


def main():
    cart = Cart()
    cart.add("coffee", 25000, 2)
    cart.add("bread", 18000)
    print("total:", cart.total(discount_percent=10))


# True only when this file is run, not when it is imported.
if __name__ == "__main__":
    main()
