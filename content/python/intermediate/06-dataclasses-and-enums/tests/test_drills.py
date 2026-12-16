import drills


def test_drill_01_point():
    p = drills.Point(1, 2)
    assert p == drills.Point(1, 2), "Point(1, 2) == Point(1, 2) is False: decorate the class with @dataclass"
    assert repr(p) == "Point(x=1, y=2)", "repr(Point(1, 2)) is " + repr(repr(p)) + ", expected 'Point(x=1, y=2)'"


def test_drill_02_basket():
    a = drills.Basket("Ana")
    b = drills.Basket("Bo")
    assert a.items == [], "Basket('Ana').items is " + repr(a.items) + ", expected []"
    a.items.append("tea")
    assert b.items == [], "adding to one basket changed another: " + repr(b.items) + "; use field(default_factory=list)"


def test_drill_03_span():
    s = drills.Span(1, 5)
    assert (s.low, s.high) == (1, 5), "Span(1, 5) has low, high " + repr((s.low, s.high))
    try:
        drills.Span(5, 1)
    except ValueError:
        pass
    else:
        assert False, "Span(5, 1) did not raise ValueError: check in __post_init__"


def test_drill_04_next_light():
    L = drills.Light
    for now, then in [(L.RED, L.GREEN), (L.GREEN, L.AMBER), (L.AMBER, L.RED)]:
        got = drills.next_light(now)
        assert got is then, f"next_light({now}) returned {got!r}, expected {then}"
