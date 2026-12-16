import textwrap
import typing
from pathlib import Path

import pytest

from loader import TextPlugin, discover, load_module, load_plugins, run_pipeline

HERE = Path(__file__).parent


def write(folder, name, body):
    (folder / name).write_text(textwrap.dedent(body))


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def test_protocol():
    assert typing.Protocol in TextPlugin.__mro__, "TextPlugin should subclass typing.Protocol"

    class Good:
        name = "g"

        def transform(self, text):
            return text

    try:
        good = isinstance(Good(), TextPlugin)
    except TypeError:
        pytest.fail("isinstance(obj, TextPlugin) raised TypeError; decorate the protocol with @runtime_checkable")
    assert good, "an object with name and transform should satisfy TextPlugin"
    assert not isinstance(object(), TextPlugin), "a plain object() has neither name nor transform"


def test_discover(tmp_path):
    for name in ["b.py", "a.py", "_private.py", "notes.txt"]:
        (tmp_path / name).write_text("")
    got = [p.name for p in discover(tmp_path) or []]
    assert got == ["a.py", "b.py"], f"discover found {got}, expected ['a.py', 'b.py']: sorted, no _ names, only .py"


def test_load_module(tmp_path):
    write(tmp_path, "answer.py", "VALUE = 6 * 7\n")
    module = load_module(tmp_path / "answer.py")
    assert getattr(module, "VALUE", None) == 42, f"load_module returned {module!r}; it should run the file and return the module"


def test_bundled_plugins():
    plugins, errors = load_plugins(HERE / "plugins")
    assert errors == {}, f"the bundled plugins gave errors: {errors}"
    assert set(plugins) == {"shout", "reverse"}, f"loaded {sorted(plugins)}, expected ['reverse', 'shout']"
    got = run_pipeline("hello", plugins, ["reverse", "shout"])
    assert got == "OLLEH!", f"'hello' through reverse then shout gave {got!r}, expected 'OLLEH!'"
    got = run_pipeline("abc", plugins, [])
    assert got == "abc", f"an empty order gave {got!r}; it should return the text unchanged"


def test_broken_plugins_are_isolated(tmp_path):
    write(tmp_path, "good.py", """
        class P:
            name = "double"
            def transform(self, text):
                return text * 2
        plugin = P()
    """)
    write(tmp_path, "syntax.py", "def broken(:\n")
    write(tmp_path, "raises.py", "raise RuntimeError('boom at import')\n")
    write(tmp_path, "missing.py", "x = 1\n")
    write(tmp_path, "wrong.py", "plugin = 'not a plugin'\n")

    plugins, errors = load_plugins(tmp_path)
    assert list(plugins) == ["double"], f"loaded {list(plugins)}, expected only ['double']"
    assert set(errors) == {"syntax", "raises", "missing", "wrong"}, f"errors has keys {sorted(errors)}, expected the four broken stems"
    assert errors["raises"].startswith("RuntimeError"), f"errors['raises'] is {errors['raises']!r}; start with type(e).__name__"
    assert "boom at import" in errors["raises"], f"errors['raises'] is {errors['raises']!r}; include the message"
    assert errors["syntax"].startswith("SyntaxError"), f"errors['syntax'] is {errors['syntax']!r}"


def test_unknown_plugin_in_pipeline():
    plugins, _ = load_plugins(HERE / "plugins")
    expect_raise(KeyError, lambda: run_pipeline("x", plugins, ["missing"]), "'missing' is not a loaded plugin")
