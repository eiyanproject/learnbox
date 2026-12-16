# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import sqlite3


# Drill 1: Insert a row with `name` into the `users` table of the connection `conn`, with a `?` placeholder, and return the new row's id. Example: the first insert into an empty table returns `1`.
# Uses: `execute` with parameters, `lastrowid`
def insert_user(conn, name):
    # The ? keeps name out of the SQL text: no injection.
    cur = conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
    return cur.lastrowid


# Drill 2: Return the SQL to insert one row into `table` with the column names in `fields`, using one `?` per field. Example: `insert_sql("users", ["name", "age"])` returns `"INSERT INTO users (name, age) VALUES (?, ?)"`.
# Uses: `join`
def insert_sql(table, fields):
    columns = ", ".join(fields)
    marks = ", ".join("?" for _ in fields)
    return f"INSERT INTO {table} ({columns}) VALUES ({marks})"


# Drill 3: Build an object of class `cls` from a database `row` tuple and its `columns` names, passing each value as a keyword argument. Example: `row_to_object(User, ["id", "name"], (1, "Ana"))` gives `User(id=1, name="Ana")`.
# Uses: `zip`, `**` in a call
def row_to_object(cls, columns, row):
    return cls(**dict(zip(columns, row)))
