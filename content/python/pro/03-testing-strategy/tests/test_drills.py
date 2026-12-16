import drills


def test_drill_01_check_add():
    drills.check_add(lambda a, b: a + b)
    for name, bug in [("multiplies", lambda a, b: a * b), ("always 5", lambda a, b: 5), ("ignores b", lambda a, b: a)]:
        try:
            drills.check_add(bug)
        except AssertionError:
            continue
        assert False, "check_add let an add that " + name + " pass: add a case that catches it"


def test_drill_02_check_rejects_text():
    drills.check_rejects_text(int)
    try:
        drills.check_rejects_text(lambda s: 0)
    except BaseException:
        pass
    else:
        assert False, "check_rejects_text passed a parse that returns 0 for 'x': use pytest.raises"
