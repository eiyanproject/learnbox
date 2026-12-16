import drills
import sqlite3


def test_drill_01_insert_user():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    assert drills.insert_user(conn, "Ana") == 1, "the first insert should return id 1"
    assert drills.insert_user(conn, "Bo'b") == 2, "the second insert should return id 2"
    rows = conn.execute("SELECT name FROM users ORDER BY id").fetchall()
    assert rows == [("Ana",), ("Bo'b",)], "the table holds " + repr(rows)


def test_drill_02_insert_sql():
    got = drills.insert_sql("users", ["name", "age"])
    assert got == "INSERT INTO users (name, age) VALUES (?, ?)", 'insert_sql("users", ["name", "age"]) returned ' + repr(got) + ', expected "INSERT INTO users (name, age) VALUES (?, ?)"'
    got = drills.insert_sql("t", ["x"])
    assert got == "INSERT INTO t (x) VALUES (?)", 'insert_sql("t", ["x"]) returned ' + repr(got) + ', expected "INSERT INTO t (x) VALUES (?)"'


def test_drill_03_row_to_object():
    from dataclasses import dataclass
    @dataclass
    class User:
        id: int
        name: str
    got = drills.row_to_object(User, ["id", "name"], (1, "Ana"))
    assert got == User(1, "Ana"), "row_to_object gave " + repr(got)
