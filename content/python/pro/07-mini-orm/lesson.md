---
title: Build a mini ORM
summary: Combine descriptors, __init_subclass__ and sqlite3 into a tiny object-relational mapper.
order: 7
files: [drills.py, orm.py]
run: python -i orm.py
hints:
  - "Work in this order, running the tests as you go: the `Field` descriptors, then `Model.__init_subclass__` and `__init__`, then `create_table`, `save` and `find`. `get` can be `find` with `id=`."
  - "`Field.__set_name__` records `self.name`; `__get__` returns `self` on the class and `obj.__dict__.get(self.name)` on an instance; `__set__` validates non-`None` values, then stores in `obj.__dict__`. `Model.__init_subclass__` collects `cls._fields = {n: f for n, f in vars(cls).items() if isinstance(f, Field)}` and sets `cls._table = cls.__name__.lower() + \"s\"`."
  - "`create_table(conn)`: `columns = \", \".join(f\"{n} {f.sql_type}\" for n, f in cls._fields.items())` and execute `CREATE TABLE IF NOT EXISTS {table} (id INTEGER PRIMARY KEY AUTOINCREMENT, {columns})`."
  - "`save(conn)`: if `self.id` is `None`, run an INSERT with one `?` per field and set `self.id = cur.lastrowid`; otherwise run `UPDATE ... SET a = ?, b = ? WHERE id = ?`. Commit and `return self`. Never format values into the SQL string."
  - "`find(conn, **filters)`: raise `ValueError` for any name not in `_fields` or `id`; build `WHERE a = ? AND b = ?` from the names, pass the values as parameters, add `ORDER BY id`, and turn each row into `cls(**dict(zip([\"id\", *cls._fields], row)))`."
---

## What you'll learn

An ORM turns classes into database tables and objects into rows, so you
stop writing the same SQL for every class. Building a small one pulls
together descriptors, `__init_subclass__` and class methods.

After this lesson you can:

- create a table, insert, update and query rows with `sqlite3`;
- pass every value as a `?` parameter, and say how that stops SQL
  injection;
- describe columns with descriptors and collect them with
  `__init_subclass__`;
- turn query rows back into objects with `zip` and keyword unpacking.

Builds on: Advanced lesson 3, *Descriptors and __slots__*, lesson 1,
*Metaprogramming*, and Intermediate lesson 1, *Functions in depth*
(keyword unpacking).

This lesson covers one table per class. It does not cover links between
tables, joins or migrations; *Optional: what real ORMs add* names them.

## Chapter 0: the words in this lesson

Every term, command and function this lesson uses, with what it means. Read
it first, or come back whenever a word is unfamiliar; each one is explained
again, with examples, where the lesson uses it.

### Terms

| Term | Meaning |
|---|---|
| **database** | an organised store of data, kept in **tables** of **rows** and **columns** |
| **ORM** (object-relational mapper) | maps classes to tables and objects to rows, writing the SQL for you |
| **declaration** | a class body that only says what columns exist; the ORM works out the rest |
| **SQL** | the standard language for relational databases |
| **SQLite** | a full SQL database stored in one file, with no server; `sqlite3` ships with Python |
| **`:memory:`** | a temporary database in memory, gone when the connection closes |
| **primary key** | a column with a unique value per row, here the automatic `id` |
| **`AUTOINCREMENT`** | ids of deleted rows are never reused |
| **cursor** | an object for reading a statement's results |
| **placeholder** (`?`) | where a value goes in SQL, passed separately so it is only treated as data |
| **transaction** / **commit** | changes not yet permanent / making them permanent |
| **SQL injection** | formatting user input into SQL so the database runs it as commands |
| **identifier** | a table or column name; it cannot be a `?` parameter, so only the ORM's own names may be used |
| **descriptor** | a class attribute whose `__get__`/`__set__` run on access; here each field |
| **class method** / **instance method** | acts on the whole table (`cls`) / on one row (`self`) |
| **relationship**, **join**, **lazy loading**, **unit of work**, **migration**, **query builder** | what real ORMs add: links between tables; combining them in a query; loading related rows on first use; batching writes; changing tables safely; complex conditions |

### SQL statements

| Statement | What it does |
|---|---|
| `CREATE TABLE IF NOT EXISTS t (...)` | makes a table, safe to repeat |
| `INSERT INTO t (a, b) VALUES (?, ?)` | adds a row |
| `UPDATE t SET a = ?, b = ? WHERE id = ?` | changes a row |
| `SELECT id, a FROM t WHERE a = ? ORDER BY id` | reads rows, sorted by id |
| `DELETE FROM t WHERE id = ?` | removes a row |
| `INTEGER`, `TEXT` | column types for whole numbers and text |

### Python names and functions

| Name | What it does |
|---|---|
| `sqlite3.connect(path)` | opens (or creates) a database |
| `conn.execute(sql, params)` | runs one statement, returning a cursor |
| `cur.lastrowid` | the id given to the new row |
| `cur.fetchall()`, `cur.fetchone()` | all result rows as tuples; one row or `None` |
| `conn.commit()` | makes the changes permanent |
| `__set_name__`, `__get__`, `__set__` | the descriptor methods behind each field |
| `__init_subclass__` | runs when `class User(Model)` is defined, to collect the fields |
| `vars(cls)` | the class's own namespace, in definition order |
| `dict(zip(names, row))`, `cls(**...)` | pair column names with a row's values; build the object |
| `isinstance(v, int) and not isinstance(v, bool)` | an int, excluding `True`/`False` |

### Errors

| Error | Means |
|---|---|
| `TypeError` | a value of the wrong type for its field, or an unknown keyword to `__init__` |
| `ValueError` | an unknown filter name passed to `find` |

---

Programs think in objects; databases think in tables of rows and columns.
Moving data between the two by hand means writing the same SQL again and
again for every class. You need an `INSERT` to save one, a `SELECT` to load
it, and code to turn each row back into an object. An **ORM**
(object-relational mapper) does that translation for you. It maps classes
to database tables and objects to rows. Real ones, such as SQLAlchemy and
Django's, are large, but the core is small. By the end of this lesson, this
works:

```python
class User(Model):
    name = Text()
    age = Integer()

User.create_table(conn)
u = User(name="Ana", age=31)
u.save(conn)                       # INSERT, sets u.id
User.find(conn, name="Ana")        # [User(id=1, name='Ana', age=31)]
```

This is the goal, not yet runnable: `Model`, `Text` and `Integer` are what
you build in the exercise.

The class body is a **declaration**: two lines say what columns a user
has. The ORM works out the table, the SQL and the conversion from that.

## sqlite3 in two minutes

**SQL** is the standard language for talking to relational databases.
**SQLite** is a full SQL database stored in one file, with no server to
run. The `sqlite3` module that talks to it ships with Python:

```pycon
>>> import sqlite3
>>> conn = sqlite3.connect(":memory:")          # or a file path
>>> conn.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, body TEXT)")
<sqlite3.Cursor object at 0x...>
>>> cur = conn.execute("INSERT INTO notes (body) VALUES (?)", ("hello",))
>>> cur.lastrowid                                # the new id
1
>>> conn.execute("SELECT id, body FROM notes WHERE body = ?", ("hello",)).fetchall()
[(1, 'hello')]
>>> conn.commit()
```

Line by line:

- `sqlite3.connect(path)` opens a database file, creating it if needed.
  `":memory:"` is a special name for a temporary database in memory, which
  vanishes when the connection closes. It is ideal for tests.
- `CREATE TABLE notes (id INTEGER PRIMARY KEY, body TEXT)` makes a table
  with two columns. `INTEGER PRIMARY KEY` means each row gets a unique
  number, filled in automatically.
- `conn.execute(sql, params)` runs one SQL statement and returns a
  **cursor**, an object for reading the results.
- `INSERT INTO notes (body) VALUES (?)` adds a row. The `?` is a
  **placeholder**: the value comes from the tuple `("hello",)`, passed
  separately. `cur.lastrowid` is the id the database gave the new row.
- `SELECT id, body FROM notes WHERE body = ?` reads rows back.
  `fetchall()` returns them as a list of tuples, one tuple per row, with
  the columns in the order you asked for.
- `conn.commit()` makes the changes permanent. Until then they belong to
  an open transaction, and are lost if the program stops.

**Always pass values as parameters (`?`), never with f-strings.** Putting
user input into SQL with an f-string opens the door to **SQL injection**.
Suppose a user types the "name" `x'); DROP TABLE users; --`. An f-string pastes
that text into your SQL, where the database runs it as commands. With a
`?`, the value is sent separately and is only ever treated as data,
whatever characters it contains. One of this lesson's tests saves exactly
that name.

Identifiers, the table and column names, cannot be parameters: `?` only
works for values. So the ORM must build those parts of the SQL from names
it defined itself: the fields declared in the class. It must reject any
other names it is handed, for example as filter keywords.

> Try it: insert a second note, `"hi"`, and predict
> `conn.execute("SELECT body FROM notes ORDER BY id").fetchall()`. Then
> predict `cur.lastrowid` for that insert.

::drill 1

## The pieces

**Descriptors** (Advanced lesson 3) describe each column and validate
values. Each field is a descriptor on the class. It knows its own name
through `__set_name__`, and it knows its SQL type:

```python
class Field:
    sql_type = "TEXT"
    def __set_name__(self, owner, name): self.name = name
    def __get__(self, obj, objtype=None): ...
    def __set__(self, obj, value): ...
```

This is a skeleton: the bodies marked `...` are for you to write.

**`__init_subclass__`** (lesson 1) runs when `class User(Model)` is
defined. That is the moment to collect the fields and decide the table
name. `vars(cls)` is the class's own namespace, a dict in definition order.
Picking out the values that are `Field`s gives you the columns, in the
order they were written:

```pycon
>>> class Field:
...     pass
...
>>> class Example:
...     name = Field()
...     age = Field()
...     def greet(self): ...
...
>>> [n for n, v in vars(Example).items() if isinstance(v, Field)]
['name', 'age']
```

**Class methods** act on the table as a whole: `create_table`, `get` and
`find`. So they receive the class as `cls`. **Instance methods** act on
one row (`save`, `delete`), so they receive the object as `self`.

The SQL statements are then built from those collected names. For `User`,
the ORM would produce:

```sql
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER)
INSERT INTO users (name, age) VALUES (?, ?)
UPDATE users SET name = ?, age = ? WHERE id = ?
SELECT id, name, age FROM users WHERE age = ? ORDER BY id
```

Only the names come from the class; every value is a `?`. `IF NOT EXISTS`
makes creating the table safe to repeat. `AUTOINCREMENT` stops ids of
deleted rows from being reused.

> Try it: write out, by hand, the four statements the ORM would build for
> a `Book` with `title`, `pages` and `author`. Which parts change, and
> which stay the same?

::drill 2

## Mapping rows back to objects

A query returns tuples, such as `(1, 'Ana', 31)`. Suppose the query always
lists the columns in a known order: `id`, then the fields in definition
order. Pairing those names with the tuple gives keyword arguments for the
class:

```pycon
>>> names = ["id", "name", "age"]
>>> row = (1, "Ana", 31)
>>> dict(zip(names, row))
{'id': 1, 'name': 'Ana', 'age': 31}
```

`cls(**dict(zip(names, row)))` then builds the object, passing each column
as a keyword argument: the unpacking from Intermediate lesson 1.

::drill 3

## Optional: what real ORMs add

Real ORMs add much more, all built on the same ideas you use here:

- relationships between tables (a user *has many* orders) and the joins to
  load them;
- lazy loading: fetching related rows only when they are first used;
- a unit of work that batches many changes into a few writes;
- migrations: changing the tables as the classes change, without losing
  data;
- a query builder for conditions beyond "equals".

## Your turn

In `orm.py`, write the fields and the `Model` base class.

- `Field` has `__set_name__`, `__get__` and `__set__`. `__get__` returns
  the descriptor itself when read on the class. On an instance it returns
  the value, or `None` if it was never set. `__set__` calls `validate`
  before storing. `None` is always allowed.
- `Integer` (`sql_type = "INTEGER"`) accepts an `int` but not a `bool`;
  `Text` (`sql_type = "TEXT"`) accepts a `str`. Wrong types raise
  `TypeError`.
- `Model`:
  - each subclass collects its fields, in definition order, into
    `cls._fields`, a dict from name to `Field`. It sets `cls._table` to the
    class name lower-cased plus `s`: `User` gives `users`;
  - `__init__(**kwargs)` accepts `id` and the field names only; any other
    keyword raises `TypeError`. Fields not given are `None`, and so is `id`
    for a new object;
  - `repr(obj)` returns text like `User(id=1, name='Ana', age=31)`: `id`
    first, then every field in order, values shown with `repr`;
  - `create_table(conn)` creates a table with an `id` column, then one
    column per field with the field's SQL type;
  - `save(conn)` inserts a new row if `id` is `None` and sets `id` to the
    new row's id; otherwise it updates the existing row. It returns the
    object itself, so `User(...).save(conn)` gives you the saved user;
  - `delete(conn)` deletes the row and sets `id` back to `None`;
  - `get(conn, id)` returns the instance with that id, or `None`;
  - `find(conn, **filters)` returns a list of instances whose fields equal
    all the given values, ordered by id. No filters returns every row. An
    unknown filter name raises `ValueError`; it must never reach the SQL;
  - every value goes through a `?` parameter.
- Each model has its own table, and they do not interfere: `Book` and
  `User` ids both start at 1.

Press **Run** and try your code at the `>>>` prompt, then **Check**. You
pass when every test passes.

## Key points

- `sqlite3.connect`, `execute`, `fetchall` and `commit` cover creating,
  writing and reading a table.
- Values always go in `?` parameters; table and column names come only
  from the class, and unknown names are refused.
- Field descriptors validate and store each column; `__init_subclass__`
  collects them from `vars(cls)` in definition order.
- `cls(**dict(zip(names, row)))` turns a row tuple back into an object.

Next: lesson 8, *Structured logging and context*, records what a program
does in a form that tools can search.
