---
title: "Microblog 6: profile pages"
summary: A page for each person at an address of its own, a form to edit your profile, and new columns in tables that already hold data.
order: 6
project: microblog
step: build
files: [app/models.py, app/forms.py, app/routes.py, app/templates/user.html, app/templates/edit_profile.html, app/templates/base.html, app/templates/index.html]
run: flask run
hints:
  - "Both columns may be empty: `about_me: so.Mapped[str | None] = so.mapped_column(sa.String(140))` and `last_seen: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True))`. Then `flask db migrate -m \"profiles\"` and `flask db upgrade`."
  - "The route is `@app.route(\"/user/<username>\")` and the function takes `username`. `find_user` from `app/accounts.py` finds the person. When it gives `None`, call `abort(404)`."
  - "Only this person's posts: `sa.select(Post).where(Post.user_id == person.id)`. Hand the person to the template under the name `user`, not `current_user`: they are two different people."
  - "`edit_profile()` begins with `form = EditProfileForm(obj=current_user)`. When the form is good: set `current_user.username` and `current_user.about_me` from `form.<field>.data`, then `db.session.commit()`, and redirect."
  - "`@app.before_request` goes on a function without parameters. Inside: `if current_user.is_authenticated:`, set `current_user.last_seen = datetime.now(timezone.utc)`, and commit. It returns nothing."
---

## What you'll learn

In a social network every person has a page. You will not write a page per
person: one function answers for all of them, and reads the name from the
address. The database gets new columns too, and this time there are people in
it already.

After this step you can:

- take a value from the address of a page;
- answer 404 when something does not exist;
- add columns to a table that is full of data;
- fill a form with what is stored, and save the changes;
- run code before every request.

Builds on: step 4, *A real database*, and step 5, *Logins*.

This step covers profiles of text. It does not cover pages that crash
(step 7, *Error pages and logs*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **profile** | the page about one person |
| **variable part** | a piece of a route in `<` and `>`, which can be anything |
| **NULL** | how a database says "no value here"; Python sees `None` |
| **nullable** | a column that may hold NULL |
| **hook** | a function a framework calls at a certain moment |
| **escape** | to turn characters such as `<` into harmless text |

---

## One route for everyone

A part of a route in angle brackets matches any text. Flask hands that text to
your function:

```python
@app.route("/book/<title>")
def book(title):
    found = db.session.scalar(sa.select(Book).where(Book.title == title))
    if found is None:
        abort(404)
    return render_template("book.html", book=found)
```

For `/book/Frankenstein`, `title` is `"Frankenstein"`. `abort(404)` stops the
function there and answers "not found". Without it, the template would get
`None`, and the page would be nonsense or a crash.

To make such an address, give `url_for` the value:

```html
<a href="{{ url_for('book', title=book.title) }}">{{ book.title }}</a>
```

Never glue addresses together yourself. A title may have a space, a `?` or a
`/` in it, and `url_for` writes those correctly.

## Two people on one page

On `/user/susan`, two people matter: susan, whose page it is, and you, who
look at it. `current_user` is always the one who looks. So pass the other
person to the template under another name:

```html
{% if user.id == current_user.id %} ... only on your own page ... {% endif %}
```

Mixing up the two is a common mistake, and on a page with an Edit button it
is a dangerous one.

## A column for rows that exist

You add two columns to `User`. Imagine the database doing it: there are
already people in the table. What should their `last_seen` be?

If the column must have a value, PostgreSQL refuses the change, because the
existing rows have none. There are two ways out:

- let the column be empty, with `so.Mapped[datetime | None]`;
- give a value for the old rows in the migration.

For these two columns, empty is the truth: nobody knows when those people were
last seen. So both are **nullable**, and every page must be ready for `None`.

> Try it: write `so.Mapped[datetime]` without `| None`, make the migration and
> run it. Read the error, then delete that migration file and do it properly.

In a template, put an `if` around a value that may be missing:

```html
{% if user.about_me %}<p>{{ user.about_me }}</p>{% endif %}
```

## A form that starts filled in

An edit page begins with what is stored. `obj` takes the start values from an
object whose attributes have the names of the fields:

```python
form = BookForm(obj=book)
if form.validate_on_submit():
    book.title = form.title.data
    db.session.commit()
```

`TextAreaField` is a field for longer text. `Length(max=140)` is a validator
from the same place as `DataRequired`. The database has the limit too, but a
text that is too long would crash there. The form explains it.

`book` came from the session, so SQLAlchemy sees the change. `commit()` saves
it, and there is no `add()`.

## Before every request

When was susan here last? You could set the time in each view function, and
forget it in the next one you write. Flask has a **hook** for this:

```python
@app.before_request
def count_visit():
    ...
```

The function runs before each request, whatever the page. If it returns
nothing, the request goes on to its view function.

A time has a method that writes it for people:

```html
{{ user.last_seen.strftime("%d %B %Y, %H:%M %Z") }}
```

`%Z` is the time zone. Without it, a reader in another country cannot tell
which 10:00 is meant.

## Text that people typed

About me is the first text on your site that others write and everyone reads.
What if someone types `<script>`? Jinja **escapes** what stands in `{{ }}`, so
the visitor sees the characters and the browser runs nothing.

You would lose that by writing `{{ user.about_me|safe }}`. Never do that with
text a person typed.

## Your turn

- `app/models.py`: `User` gets `about_me` (at most 140 characters) and
  `last_seen` (with a time zone). Both may be empty. Make a migration, read it
  and run it.
- `app/routes.py`:
  - a function before each request, which sets `last_seen` of the person who
    is logged in;
  - `user(username)` at `/user/<username>`, for people who are logged in. An
    unknown name is a 404. The page has the username in an `<h1>`, `about_me`,
    a line that begins with `Last seen`, and this person's posts, the newest
    first;
  - `edit_profile()` at `/edit_profile`, for people who are logged in. It
    saves the changes and goes back to the profile.
- `app/forms.py`: `EditProfileForm` with `username`, `about_me` and `submit`.
- The templates `user.html` and `edit_profile.html`. Your own profile has a
  link to `/edit_profile`; others do not.
- `base.html`: a link to your profile, for people who are logged in.
- `index.html`: the name of each post's author links to their profile.

Press **Run**, then **Open app**. Look at your own profile, change it, and
look at susan's. Then press **Check**. You pass when every test passes.

## Key points

- `<name>` in a route becomes a parameter of the function; `abort(404)` ends a
  request for something that does not exist.
- `current_user` is the person who looks, never the person on the page.
- A new column needs an answer for the rows that exist: here, empty.
- `obj=` fills a form with what is stored, and `commit()` saves the changes.
- `@app.before_request` runs before every page.

Next: step 7, *Error pages and logs*, which starts with a message from a user.
