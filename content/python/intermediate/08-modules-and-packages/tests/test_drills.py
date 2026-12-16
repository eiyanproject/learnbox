import drills


def test_drill_01_hypotenuse():
    got = drills.hypotenuse(3, 4)
    assert got == 5.0, 'hypotenuse(3, 4) returned ' + repr(got) + ', expected 5.0'
    got = drills.hypotenuse(5, 12)
    assert got == 13.0, 'hypotenuse(5, 12) returned ' + repr(got) + ', expected 13.0'


def test_drill_02_module_name():
    import json, math
    for m in (math, json):
        got = drills.module_name(m)
        assert got == m.__name__, "module_name(" + m.__name__ + ") returned " + repr(got)
