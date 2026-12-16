import drills


def test_drill_01_make_class():
    Box = drills.make_class("Box", 3)
    assert isinstance(Box, type), "make_class returned " + repr(Box) + ", expected a class"
    assert Box.__name__ == "Box", "its __name__ is " + repr(Box.__name__)
    assert Box.value == 3 and Box().value == 3, "Box.value should be 3"


def test_drill_02_plugin():
    drills.Plugin.registry.clear()
    class A(drills.Plugin):
        pass
    class B(A):
        pass
    assert drills.Plugin.registry == ["A", "B"], "registry is " + repr(drills.Plugin.registry) + ", expected ['A', 'B']"


def test_drill_03_add_describe():
    @drills.add_describe
    class Cup:
        pass
    assert Cup is not None, "add_describe returned None: return the class"
    got = Cup().describe()
    assert got == "I am a Cup", "Cup().describe() returned " + repr(got)
