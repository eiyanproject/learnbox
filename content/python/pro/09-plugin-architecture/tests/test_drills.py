import drills


def test_drill_01_load_from_path(tmp_path):
    p = tmp_path / "m.py"
    p.write_text("X = 1\n")
    m = drills.load_from_path("m", p)
    assert getattr(m, "X", None) == 1, "the loaded module's X is " + repr(getattr(m, "X", None))


def test_drill_02_describe_failure():
    def boom():
        raise RuntimeError("boom")
    got = drills.describe_failure(boom)
    assert got == "RuntimeError: boom", "describe_failure gave " + repr(got)
    assert drills.describe_failure(lambda: 1) is None, "a function that works should give None"
