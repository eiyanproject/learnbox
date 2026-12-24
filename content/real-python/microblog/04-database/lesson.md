---
title: "Microblog 4: a real database"
summary: Users and posts in PostgreSQL. You describe the tables as Python classes and change them with migrations.
order: 4
project: microblog
step: build
files: [.env, config.py, app/__init__.py, app/models.py, app/routes.py, seed.py]
run: flask run
hints:
  - "`config.py` gets `SQLALCHEMY_DATABASE_URI = os.environ[\"DATABASE_URL\"]`. In `app/__init__.py`, call `load_dotenv()` before `from config import Config`, or the setting is not there yet."
  - "In `app/__init__.py`, after `app.config.from_object(Config)`: `db = SQLAlchemy(app)` and `migrate = Migrate(app, db)`. The last line becomes `from app import models, routes`."
  - "Both models look like `Book` and `Author` in the text. The time: `timestamp: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), index=True, default=lambda: datetime.now(timezone.utc))`."
  - "The order of the commands: `createdb microblog`, `flask db init` (once ever), `flask db migrate -m \"users and posts\"`, `flask db upgrade`. Run the last two again after each change to the models."
  - "In `index()`: `posts = db.session.scalars(sa.select(Post).order_by(Post.timestamp.desc())).all()`. The template needs no change."
---

## What you'll learn

The posts on your home page are a list in the code. They are gone when you
change the code, and nobody can add one. Real apps keep their data in a
**database**: a separate program that stores it safely.

After this step you can:

- describe tables as Python classes, with rules the database enforces;
- connect one table to another;
- save objects and ask for them again;
- change a database step by step with migrations.

Builds on: step 3, *Forms*, and Python Beginner's *Classes*.

This step covers two tables. It does not cover passwords
(step 5, *Logins*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **table** | data in rows and columns, one row per thing |
| **SQL** | the language databases are asked questions in |
| **SQLAlchemy** | the library that turns classes and objects into tables and rows |
| **model** | a class that describes one table |
| **primary key** | the column that identifies a row, here `id` |
| **foreign key** | a column with the `id` of a row in another table |
| **unique** | no two rows may have the same value |
| **index** | an extra list the database keeps so that it can search a column fast |
| **session** | here: the changes you are preparing for the database |
| **time zone** | what tells you which moment "10:00" is |
| **lambda** | a small function without a name, written on one line |

---

## A separate program

PostgreSQL runs on this machine beside your app. Your app connects to it,
sends it SQL and gets rows back. Many programs can use one database at the
same time, and it keeps the data through crashes and restarts.

Where the database is depends on the machine, so it is a setting. This step
brought a file named `.env`:

```bash
DATABASE_URL=postgresql+psycopg:///microblog?host=/run/postgresql
```

Read it as: a PostgreSQL database, reached with the library `psycopg`, named
`microblog`, on this machine. If the name in your file is another one, use
that name wherever this text says `microblog`.

`.gitignore` lists `.env`, so Git never stores it. On a real server this file
holds passwords.

Two lines at the start of `app/__init__.py` read it. They come before the
import of `Config`, which needs the setting:

```python
from dotenv import load_dotenv

load_dotenv()
```

Then `os.environ["DATABASE_URL"]` in `Config` finds it. Flask-SQLAlchemy looks
for the setting named `SQLALCHEMY_DATABASE_URI`.

## Tables as classes

Two objects connect the app to its database. They go in `app/__init__.py`,
after the settings:

```python
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)
migrate = Migrate(app, db)
```

A model is a class based on `db.Model`. This is a library with authors and
books:

```python
import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db


class Author(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(80), unique=True)

    books: so.Mapped[list["Book"]] = so.relationship(back_populates="author")


class Book(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(200))
    author_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(Author.id), index=True)

    author: so.Mapped[Author] = so.relationship(back_populates="books")
```

- `so.Mapped[str]` says what type the value has in Python. A column must have a
  value, unless you write `so.Mapped[str | None]`.
- `sa.String(80)` is the type in the database: text of at most 80 characters.
- `unique=True` makes the **database** refuse a second row with that value. A
  check in your code is not enough: two requests can arrive at the same time.
- `author_id` holds the `id` of a row in the other table.
- The two `relationship` lines add no columns. They let you write
  `book.author.name` and `author.books`.

## When was it written?

A post needs its time. `default` fills it in, and it takes a **function**, so
the time is worked out for each new post:

```python
created: so.Mapped[datetime] = so.mapped_column(
    sa.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
)
```

With `default=datetime.now(timezone.utc)`, without `lambda`, every post would
get the time at which the app started.

Store times in UTC, with their time zone. Then a server in Tokyo and one in
London agree on which post came first.

## Migrations

Describing a table does not create it. And later, when you add a column, the
table is already full of data that must stay. **Migrations** handle both: each
one is a small Python file that changes the database from one state to the
next.

```bash
createdb microblog                          # an empty database, once
flask db init                               # makes the migrations folder, once
flask db migrate -m "users and posts"       # compares models and database, writes a file
flask db upgrade                            # runs the files that have not run yet
```

Stop the running app first with `Ctrl+C`, or open a second terminal page.

The first `flask db` command ends with a request to edit `alembic.ini`. You do
not need to: Flask-Migrate takes the address from your settings.

Read the new file in `migrations/versions` before you run `upgrade`. It is
code that will change a database. The files belong in Git: on another machine,
`flask db upgrade` builds the same tables.

> Try it: look at the result with `psql microblog`. `\dt` lists the tables,
> `\d post` describes one, and `\q` leaves.

## Saving and asking

Changes gather in a **session**, and `commit()` saves them all together. If
something goes wrong halfway, nothing is saved:

```python
author = Author(name="Mary Shelley")
db.session.add(author)
db.session.add(Book(title="Frankenstein", author=author))
db.session.commit()
```

To ask, build a query and let the session run it:

```python
query = sa.select(Book).order_by(Book.title.desc())
books = db.session.scalars(query).all()

one = db.session.scalar(sa.select(Author).where(Author.name == "Mary Shelley"))
```

`scalars(...).all()` gives a list of objects. `scalar(...)` gives one object,
or `None`.

> Try it: `flask shell` starts Python with your app loaded. Type
> `from app.models import User`, then make one and save it.

## Your turn

- `config.py`: `SQLALCHEMY_DATABASE_URI`, from the environment variable
  `DATABASE_URL`.
- `app/__init__.py`: load `.env`, create `db` and `migrate`, and import
  `models` at the end, with `routes`.
- `app/models.py`, two models:
  - `User`: `id`, `username` (at most 64 characters) and `email` (at most
    120), both unique, and `posts`;
  - `Post`: `id`, `body` (at most 140 characters), `timestamp` (with a time
    zone, the time now by default), `user_id` and `author`.
- Create the database, make the migration, and run it.
- `index()` in `app/routes.py` shows the posts from the database, the newest
  first.

`python seed.py` adds a few people and posts to look at. Then press **Run**
and **Open app**. Press **Check** when the page shows them. You pass when every
test passes. The tests use a database of their own.

## Key points

- A model describes a table, and its rules are enforced by the database.
- A foreign key and two `relationship` lines connect two tables.
- `db.session.commit()` saves all changes together or none.
- After each change to a model: `flask db migrate`, read the file, then
  `flask db upgrade`.
- `default` takes a function, and times are stored with a time zone.

Next: step 5, *Logins*, where users get a password.
