import pytest

from meta import FinalMeta, Plugin, auto_repr, make_record


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_plugins_register_themselves():
    class CsvExport(Plugin, name="csv"):
        def __init__(self, sep=","):
            self.sep = sep

    class Markdown(Plugin):
        pass

    registry = getattr(Plugin, "registry", {})
    assert registry.get("csv") is CsvExport, "a subclass with name='csv' should be in Plugin.registry['csv']"
    assert registry.get("markdown") is Markdown, "a subclass with no name should register as its lower-cased class name"
    exporter = Plugin.create("csv", ";")
    assert isinstance(exporter, CsvExport), f"Plugin.create('csv', ';') returned {exporter!r}, expected a CsvExport"
    assert exporter.sep == ";", "create should pass its extra arguments to the plugin's constructor"


def test_unknown_plugin():
    expect_raise(KeyError, lambda: Plugin.create("nope"), "Plugin.create with an unknown name")


def test_plugin_uses_init_subclass():
    assert "__init_subclass__" in Plugin.__dict__, "Plugin should define __init_subclass__"


def test_auto_repr():
    @auto_repr
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    got = repr(Point(1, "a"))
    assert got == "Point(x=1, y='a')", f"repr(Point(1, 'a')) is {got!r}, expected \"Point(x=1, y='a')\""


def test_auto_repr_returns_class():
    @auto_repr
    class Empty:
        pass

    assert isinstance(Empty, type), f"after @auto_repr, Empty is {Empty!r}; the decorator must return cls"
    assert repr(Empty()) == "Empty()", f"repr(Empty()) is {repr(Empty())!r}, expected 'Empty()'"


def test_make_record():
    Person = make_record("Person", ["name", "age"])
    assert isinstance(Person, type), f"make_record returned {Person!r}; build a class with type(name, (), {{...}})"
    assert Person.__name__ == "Person", f"the class is named {Person.__name__!r}, expected 'Person'"
    p = Person("ana", 31)
    assert (p.name, p.age) == ("ana", 31), f"Person('ana', 31) has name, age {(p.name, p.age)!r}"
    assert Person.__slots__ == ("name", "age"), f"__slots__ is {Person.__slots__!r}, expected ('name', 'age')"

    def add_email():
        p.email = "x"

    expect_raise(AttributeError, add_email, "__slots__ should stop new attributes such as email")


def test_make_record_argument_count():
    Pair = make_record("Pair", ["a", "b"])
    assert isinstance(Pair, type), f"make_record returned {Pair!r}, not a class"
    expect_raise(TypeError, lambda: Pair(1), "Pair has two fields, so Pair(1) is one argument short")


def test_final_classes():
    class Base(metaclass=FinalMeta):
        pass

    class Sealed(Base, final=True):
        pass

    class Child(Base):
        pass

    assert isinstance(Sealed, FinalMeta) and isinstance(Child, FinalMeta), "subclasses of Base should be made by FinalMeta"

    def subclass_sealed():
        class Nope(Sealed):
            pass

    expect_raise(TypeError, subclass_sealed, "Sealed was created with final=True, so subclassing it must fail")


def test_final_directly_on_root():
    class Root(metaclass=FinalMeta, final=True):
        pass

    def subclass_root():
        class Sub(Root):
            pass

    expect_raise(TypeError, subclass_root, "Root was created with final=True, so subclassing it must fail")
