import drills


def test_drill_01_counter():
    c = drills.Counter()
    assert c.count == 0, "Counter().count is " + repr(c.count) + ", expected 0"
    c.add()
    c.add()
    assert c.count == 2, "after two add() calls count is " + repr(c.count) + ", expected 2"


def test_drill_02_wallet():
    a = drills.Wallet(10)
    b = drills.Wallet(10)
    a.spend(3)
    assert a.amount == 7, "Wallet(10) after spend(3) has amount " + repr(a.amount) + ", expected 7"
    assert b.amount == 10, "spending from one wallet changed another to " + repr(b.amount) + ": store the amount on self"


def test_drill_03_money():
    got = repr(drills.Money(5))
    assert got == "Money(5)", "repr(Money(5)) is " + repr(got) + ", expected 'Money(5)'"
    assert drills.Money(5) == drills.Money(5), "Money(5) == Money(5) is False: add __eq__"
    assert drills.Money(5) != drills.Money(6), "Money(5) == Money(6) is True: compare the amounts"
    assert drills.Money(5) != 5, "Money(5) == 5 is True: only a Money should be equal to a Money"
