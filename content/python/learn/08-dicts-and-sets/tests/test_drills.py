import drills


def test_drill_01_price_of():
    got = drills.price_of({"tea": 3}, "tea")
    assert got == 3, 'price_of({"tea": 3}, "tea") returned ' + repr(got) + ', expected 3'
    got = drills.price_of({"tea": 3}, "jam")
    assert got == 0, 'price_of({"tea": 3}, "jam") returned ' + repr(got) + ', expected 0'


def test_drill_02_total_value():
    got = drills.total_value({"a": 2, "b": 5})
    assert got == 7, 'total_value({"a": 2, "b": 5}) returned ' + repr(got) + ', expected 7'
    got = drills.total_value({})
    assert got == 0, 'total_value({}) returned ' + repr(got) + ', expected 0'


def test_drill_03_letter_counts():
    got = drills.letter_counts("noon")
    assert got == {"n": 2, "o": 2}, 'letter_counts("noon") returned ' + repr(got) + ', expected {"n": 2, "o": 2}'
    got = drills.letter_counts("")
    assert got == {}, 'letter_counts("") returned ' + repr(got) + ', expected {}'


def test_drill_04_scores_by_name():
    got = drills.scores_by_name([("Ana", 3), ("Bo", 5), ("Ana", 4)])
    assert got == {"Ana": [3, 4], "Bo": [5]}, 'scores_by_name([("Ana", 3), ("Bo", 5), ("Ana", 4)]) returned ' + repr(got) + ', expected {"Ana": [3, 4], "Bo": [5]}'
    got = drills.scores_by_name([])
    assert got == {}, 'scores_by_name([]) returned ' + repr(got) + ', expected {}'


def test_drill_05_unique_count():
    got = drills.unique_count([3, 1, 3, 2])
    assert got == 3, 'unique_count([3, 1, 3, 2]) returned ' + repr(got) + ', expected 3'
    got = drills.unique_count([])
    assert got == 0, 'unique_count([]) returned ' + repr(got) + ', expected 0'


def test_drill_06_only_in_first():
    got = drills.only_in_first(["x", "y", "x"], ["y"])
    assert got == ["x"], 'only_in_first(["x", "y", "x"], ["y"]) returned ' + repr(got) + ', expected ["x"]'
    got = drills.only_in_first(["c", "a", "b"], [])
    assert got == ["a", "b", "c"], 'only_in_first(["c", "a", "b"], []) returned ' + repr(got) + ', expected ["a", "b", "c"]'
