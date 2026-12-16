import drills
import functools


def test_drill_01_make_power():
    cube = drills.make_power(3)
    assert isinstance(cube, functools.partial), "make_power(3) returned " + repr(cube) + ", expected a functools.partial"
    assert cube(2) == 8, "make_power(3)(2) is " + repr(cube(2)) + ", expected 8"


def test_drill_02_product():
    got = drills.product([2, 3, 4])
    assert got == 24, 'product([2, 3, 4]) returned ' + repr(got) + ', expected 24'
    got = drills.product([])
    assert got == 1, 'product([]) returned ' + repr(got) + ', expected 1'


def test_drill_03_by_second():
    got = drills.by_second([("a", 3), ("b", 1)])
    assert got == [("b", 1), ("a", 3)], 'by_second([("a", 3), ("b", 1)]) returned ' + repr(got) + ', expected [("b", 1), ("a", 3)]'


def test_drill_04_kind():
    got = drills.kind("hi")
    assert got == "text", 'kind("hi") returned ' + repr(got) + ', expected "text"'
    got = drills.kind(5)
    assert got == "number", 'kind(5) returned ' + repr(got) + ', expected "number"'
    got = drills.kind(2.5)
    assert got == "other", 'kind(2.5) returned ' + repr(got) + ', expected "other"'


def test_drill_05_document():
    doc = drills.Document("to be or not")
    assert doc.words == ["to", "be", "or", "not"], "words is " + repr(doc.words)
    doc.words
    assert doc.computed == 1, "words was worked out " + repr(doc.computed) + " times, expected 1: use @cached_property"
