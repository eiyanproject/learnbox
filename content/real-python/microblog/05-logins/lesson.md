---
title: "Microblog 5: logins"
summary: Accounts with passwords. A colleague began the file and left six functions unwritten. You finish them and connect the file to the app.
order: 5
project: microblog
step: missing
files: [app/accounts.py, app/models.py, app/__init__.py, app/routes.py, app/templates/base.html, app/templates/index.html, app/templates/register.html]
run: flask run
hints:
  - "Connect first, then fill in. In `app/__init__.py`: `login_manager = LoginManager(app)`, `login_manager.login_view = \"login\"`, and `accounts` in the last import. Delete the old `login()` from `app/routes.py`, or Flask complains that the name is used twice."
  - "`User` needs a second base class and a new column: `class User(UserMixin, db.Model)` and `password_hash: so.Mapped[str | None] = so.mapped_column(sa.String(256))`. Then `flask db migrate -m \"password hashes\"` and `flask db upgrade`."
  - "`password_matches`: first the cases without anything to compare, `if user is None or user.password_hash is None: return False`. Then return what `check_password_hash(user.password_hash, password)` says."
  - "`safe_next`: three conditions joined with `and`. There is a target, it starts with `\"/\"`, and `target[1:2]` is not one of `(\"/\", \"\\\\\")`. A slice gives an empty string where an index would raise an error."
  - "`create_account`: make the `User`, call your own `set_password(user, password)`, then `db.session.add(user)` and `db.session.commit()`. `validate_username` calls `find_user(field.data)` and raises `ValidationError` when it finds someone."
---

## What you'll learn

Your app has users, but anyone can claim to be one of them. This step adds
passwords, registration and pages that need a login. Mistakes here are how
real sites get broken into, so you will see what each check is for.

This time you do not start from nothing. The step brought `app/accounts.py`,
as a colleague left it: the pages are written, and six functions are missing.

After this step you can:

- find your way in code someone else began, and finish it;
- store passwords so that a stolen database does not reveal them;
- keep a person logged in from one page to the next;
- close three holes that login pages often have.

Builds on: step 3, *Forms*, and step 4, *A real database*.

This step covers logging in with a password. It does not cover a forgotten
one: this app sends no mail yet.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **hash** | a value worked out from a text, which cannot be turned back into it |
| **salt** | random characters mixed into a hash, so that equal passwords differ |
| **session** | here: what the app remembers about one visitor, kept in a signed cookie |
| **cookie** | a small value the browser stores and sends back with every request |
| **mixin** | a class that adds methods to another class |
| **query string** | the part of an address after `?`, such as `next=/index` |
| **open redirect** | a page that sends visitors to any address it is given |
| **backslash** | the character `\`, which some browsers read as `/` |

---

## Never store a password

If the database is ever stolen, every password in it is known. Many people use
the same one elsewhere. So the app stores a **hash**:

```python
from werkzeug.security import check_password_hash, generate_password_hash

stored = generate_password_hash("tea with milk")
# scrypt:32768:8:1$Yx1kT0ZbQ2mW$5a1f9c...

check_password_hash(stored, "tea with milk")   # True
check_password_hash(stored, "tea")             # False
```

A hash cannot be turned back into the password. To check a login, the app
hashes what was typed and compares. The random part after `$` is the **salt**.

> Try it: run `generate_password_hash("tea")` twice in `flask shell`. Why are
> the two results different, and why is that useful?

## Staying logged in

Each request stands alone: the server does not know that two of them come from
the same person. After a login, the library Flask-Login puts the user's `id` in
the session. The browser sends it back each time, signed with your secret key.

It needs four things from you:

```python
login_manager = LoginManager(app)
login_manager.login_view = "login"
```

- These two lines, in `app/__init__.py`. The second names the view function of
  your login page.
- `UserMixin` as a base class of `User`, which adds methods such as
  `is_authenticated`.
- A function that finds a user by `id`. `accounts.py` has it: `load_user`.
- `@login_required` on each view function that needs a login. It goes on the
  line right before `def`, after the routes.

In every template and view function, `current_user` is then the person who is
logged in, or a stand-in whose `is_authenticated` is `False`.

## Three holes

**Telling strangers who has an account.** With "no such user" and "wrong
password" as two messages, anyone can test which names exist. The login page
uses one message for both.

**Trusting the check in the form.** `validate_username` gives a friendly
message when a name is taken. The rule itself is `unique=True` in the database,
from step 4. Two people can press Register at the same moment.

**Sending people anywhere.** Open `/index` without a login, and you land on
`/login?next=/index`. After the login you go where `next` says. But anyone can
write such a link:

```text
http://your-app/login?next=https://evil.example/login
```

You log in on the real site, and end up on a copy that asks for your password
"again". This is an **open redirect**. So `next` may only be a path of this
site. `//evil.example` starts with a slash too, and browsers read it as another
site. Some read `/\evil.example` the same way.

## Finding your way

Read `app/accounts.py` once from start to end before you write anything. Each
missing function has a text that says what it must do. Look at who calls it,
too: the call shows what goes in and what is expected back.

A function that is not written yet raises `NotImplementedError`. In the
browser that is a 500, and the terminal names the function.

## Your turn

First connect the file:

- `app/models.py`: `User` gets `UserMixin`, and a column `password_hash` of at
  most 256 characters. It may be empty, because users exist already. Make a
  migration and run it.
- `app/__init__.py`: create `login_manager`, set its `login_view`, and import
  `accounts` at the end, with the others.
- `app/routes.py`: delete the old `login()`, because `accounts.py` has a new
  one. Put `@login_required` on `index()`. The made-up `user` can go.
- `app/templates/index.html`: greet `current_user`.
- `app/templates/base.html`: show **Log out** to people who are logged in, and
  **Log in** and **Register** to everyone else. The view functions are named
  `logout`, `login` and `register`.

Then write the six functions in `app/accounts.py`:

- `set_password`, `password_matches`, `find_user`, `safe_next`,
  `create_account`, and `validate_username` in the form.

Press **Run**, then **Open app**. Register, log in, and log out again. Then
press **Check**. You pass when every test passes.

## Key points

- Read the code around a missing function, and the calls to it, before you
  write it.
- Store a salted hash, never the password.
- The session remembers the user's `id`; `current_user` and `@login_required`
  do the rest.
- One message for every failed login, and `?next=` only for pages of your own
  site.

This is the last step for now. Save your work with a commit: the next steps
build on it.
