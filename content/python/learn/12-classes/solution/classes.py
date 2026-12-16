class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []  # created here, so every account gets its own list

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(f"deposit must be positive, got {amount}")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        # Both checks come before any change, so a refused withdrawal leaves
        # balance and history exactly as they were.
        if amount <= 0:
            raise ValueError(f"withdrawal must be positive, got {amount}")
        if amount > self.balance:
            raise ValueError(f"cannot withdraw {amount} from {self.balance}")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def transfer_to(self, other, amount):
        # withdraw first: if it raises, deposit never runs and nothing moved.
        self.withdraw(amount)
        other.deposit(amount)

    def __repr__(self):
        # !r adds the quotes around the owner's name.
        return f"Account({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        # The isinstance check makes comparing with a non-Account False
        # instead of an error on other.owner.
        return isinstance(other, Account) and (self.owner, self.balance) == (other.owner, other.balance)
