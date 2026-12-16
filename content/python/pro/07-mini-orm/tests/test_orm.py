import sqlite3

import pytest

from orm import Field, Integer, Model, Text


class User(Model):
    name = Text()
    age = Integer()


class Book(Model):
    title = Text()
    pages = Integer()
    author = Text()


@pytest.fixture
def conn():
    c = sqlite3.connect(":memory:")
    User.create_table(c)
    Book.create_table(c)
    yield c
    c.close()


def expect_raise(error, call, why):
    """Run call(); fail with a helpful message unless it raises error."""
    try:
        call()
    except error:
        return
    except Exception as e:
        pytest.fail(f"raised {type(e).__name__}({e}) but expected {error.__name__}: {why}")
    pytest.fail(f"nothing was raised, expected {error.__name__}: {why}")


def count(conn, table):
    return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


def test_fields_collected_in_order():
    assert list(User._fields) == ["name", "age"], f"User._fields has {list(User._fields)}, expected ['name', 'age']"
    assert list(Book._fields) == ["title", "pages", "author"], f"Book._fields has {list(Book._fields)}"
    assert (User._table, Book._table) == ("users", "books"), f"the tables are {User._table!r} and {Book._table!r}"
    assert isinstance(User.__dict__["age"], Field), "User.age read on the class should return the Field itself"


def test_create_table_columns(conn):
    cols = [row[1] for row in conn.execute("PRAGMA table_info(users)")]
    assert cols == ["id", "name", "age"], f"the users table has columns {cols}, expected ['id', 'name', 'age']"


def test_validation():
    expect_raise(TypeError, lambda: User(name=5), "a Text field given 5")
    expect_raise(TypeError, lambda: User(age="old"), "an Integer field given 'old'")
    expect_raise(TypeError, lambda: User(age=True), "an Integer field given True (a bool)")
    expect_raise(TypeError, lambda: User(email="x@y"), "email is not a field of User")
    assert User(name=None).name is None, "None should be allowed for every field"


def test_repr():
    got = repr(User(name="Ana", age=31))
    assert got == "User(id=None, name='Ana', age=31)", f"repr is {got!r}, expected \"User(id=None, name='Ana', age=31)\""


def test_insert_sets_id_and_get(conn):
    u = User(name="Ana", age=31).save(conn)
    assert u is not None, "save(conn) should return the object itself"
    assert u.id == 1, f"the first saved user has id {u.id!r}, expected 1 (use cur.lastrowid)"
    loaded = User.get(conn, 1)
    assert repr(loaded) == "User(id=1, name='Ana', age=31)", f"User.get(conn, 1) returned {loaded!r}"
    assert User.get(conn, 99) is None, "User.get for a missing id should return None"


def test_update(conn):
    u = User(name="Ana", age=31).save(conn)
    u.age = 32
    u.save(conn)
    got = User.get(conn, u.id)
    assert got is not None and got.age == 32, f"after age = 32 and save, the stored user is {got!r}"
    n = count(conn, "users")
    assert n == 1, f"saving an existing user twice left {n} rows; UPDATE when id is set"


def test_find_filters_and_order(conn):
    for name, age in [("Budi", 30), ("Ana", 30), ("Citra", 45)]:
        User(name=name, age=age).save(conn)
    got = [u.name for u in User.find(conn, age=30)]
    assert got == ["Budi", "Ana"], f"find(age=30) gave {got}, expected ['Budi', 'Ana'] (ordered by id)"
    got = [u.name for u in User.find(conn, age=30, name="Ana")]
    assert got == ["Ana"], f"find(age=30, name='Ana') gave {got}; join the conditions with AND"
    assert len(User.find(conn)) == 3, "find with no filters should return every row"


def test_find_rejects_unknown_fields(conn):
    expect_raise(ValueError, lambda: User.find(conn, **{"age; DROP TABLE users": 1}), "a filter name that is not a field")


def test_values_are_parameters_not_sql(conn):
    evil = "x'); DROP TABLE users; --"
    User(name=evil, age=1).save(conn)
    found = User.find(conn, name=evil)
    assert found and found[0].name == evil, "a name containing SQL should be stored and found as plain text; use ? parameters"
    assert count(conn, "users") == 1, "the users table should still hold one row"


def test_delete(conn):
    u = User(name="Ana", age=1).save(conn)
    u.delete(conn)
    assert u.id is None, f"after delete, id is {u.id!r}, expected None"
    assert User.find(conn) == [], "after delete, the table should be empty"


def test_models_are_independent(conn):
    Book(title="Dune", pages=412, author="Herbert").save(conn)
    User(name="Ana", age=31).save(conn)
    book, user = Book.get(conn, 1), User.get(conn, 1)
    assert book is not None and book.title == "Dune", f"Book.get(conn, 1) returned {book!r}"
    assert user is not None and user.name == "Ana", f"User.get(conn, 1) returned {user!r}; each model needs its own table"
