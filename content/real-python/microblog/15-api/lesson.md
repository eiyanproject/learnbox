---
title: "Microblog 15: a JSON API"
summary: Your app speaks to programs as well as to people. You write the addresses, the tokens that open them and the errors a program can read.
order: 15
project: microblog
step: build
files: [app/api/__init__.py, app/api/tokens.py, app/api/users.py, app/api/posts.py, app/api/errors.py, app/errors.py, app/models.py, app/__init__.py]
run: flask run
hints:
  - "Begin with the blueprint and one address without a token, and try it with `curl`. In `create_app()`: `app.register_blueprint(api_bp, url_prefix=\"/api\")`. The routes in the blueprint leave out `/api`."
  - "`request.authorization` is `None` or has `type`. For `basic` it has `username` and `password`, for `bearer` it has `token`. `password_matches(None, ...)` gives `False`, so an unknown name needs no case of its own."
  - "The hash: `hashlib.sha256(token.encode()).hexdigest()`. Save `Token(token_hash=..., user_id=user.id, expires=datetime.now(timezone.utc) + timedelta(hours=1))`, and return the token itself with 201."
  - "`token_required(view)` defines a function `check_first(*args, **kwargs)` with `@wraps(view)`, and returns it. Inside: find the row by the hash, `abort(401)` when it is missing or has expired, set `g.api_user`, then `return view(*args, **kwargs)`. In the routes, `@token_required` stands right before `def`."
  - "JSON for every `abort()`: `@bp.errorhandler(HTTPException)` on a function that returns `{\"error\": error.name, \"message\": error.description}, error.code`. For an address under `/api/` that has no route, the handlers in `app/errors.py` look at `request.path.startswith(\"/api/\")`."
---

## What you'll learn

A phone app, a script, another website: they all want your data, and none of
them wants HTML. An **API** gives them the same data in a form that programs
read. In the last part of this course, a program of yours will use this one.

After this step you can:

- design addresses for data, with the right methods and status codes;
- let programs in with a token instead of a password;
- write a decorator that guards a view function;
- check data that no form has checked for you;
- decide, field by field, what leaves the server.

Builds on: step 5, *Logins*, step 9, *Posts and pages of results*, and step 11,
*Blueprints*.

This step covers posts and users. It does not cover limits on how often a
program may ask.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **API** | the addresses of an app that are meant for programs |
| **JSON** | text that holds data, in a form most languages can read |
| **resource** | a thing with an address, such as one post |
| **header** | a line with a name and a value, sent before the body |
| **Basic** | sending a username and password in the header `Authorization` |
| **Bearer** | sending a token in that header: whoever *bears* it is let in |
| **curl** | a command that sends requests from the terminal |
| **closure** | a function that remembers names from the function around it |

---

## Addresses for things

An API gives each kind of thing an address. The **method** says what to do
with it:

| Request | Meaning | Answer |
|---|---|---|
| `POST /api/tokens` | give me a token for this password | 201 |
| `DELETE /api/tokens` | forget my token | 204 |
| `GET /api/users/2` | one user | 200 |
| `GET /api/posts?page=2` | a page of posts | 200 |
| `GET /api/posts/7` | one post | 200 |
| `POST /api/posts` | write a post | 201 |

201 means "created", and 204 "done, and there is nothing to show". For errors,
a program looks at the number first:

| Code | Meaning |
|---|---|
| 400 | what you sent makes no sense |
| 401 | I do not know who you are |
| 404 | there is no such thing |

In Flask, a dictionary becomes JSON by itself. A view function may return the
status and headers too:

```python
return {"id": 7}, 201, {"Location": "/api/parcels/7"}
```

## A token instead of a password

A browser has a cookie. A program could send the password with every request,
but then it would have to keep it. So it sends the password once and gets a
**token**: a long random text that works for an hour.

```bash
curl -X POST -u susan:her-password http://localhost:5000/api/tokens
curl -H "Authorization: Bearer the-token" http://localhost:5000/api/posts
```

`-u` sends the name and password as **Basic**. Flask reads both kinds into
`request.authorization`.

Tokens open accounts, so treat them like passwords. Store a hash, and show the
token only once, in the answer that creates it. A plain, fast hash is enough
here. Passwords need a slow one with a salt, because people choose bad ones.
Nobody can guess 32 random bytes.

`secrets.token_urlsafe(32)` makes one. Never use the module `random` for this:
its numbers can be predicted.

## A guard for view functions

Nearly every address needs the check for a token. You know `@login_required`.
Now you write your own such **decorator**: a function that takes a function
and returns another one in its place.

This one counts calls:

```python
from functools import wraps


def counted(view):
    @wraps(view)
    def count_first(*args, **kwargs):
        print("called", view.__name__)
        return view(*args, **kwargs)

    return count_first
```

- `count_first` runs instead of the view function. It does its own work and
  then calls the real one.
- `*args, **kwargs` takes whatever arguments come, and hands them on.
- `count_first` still knows `view` after `counted` has ended. That is a
  **closure**.
- `@wraps(view)` gives it the name of the original. Flask uses names as
  endpoints, and without this, all of them would be `count_first`.

The decorators nearest to `def` work first, so `@bp.route` comes first in the
file and your guard comes right before `def`.

`g` is a place for values that live as long as one request. The guard puts the
user there, and the view function reads it.

## Only the token counts

A person who is logged in has a cookie, and the browser sends it to `/api` as
well. The API must not accept it. It has no CSRF tokens, so another site could
make that browser post. A Bearer token has no such problem: no browser sends
it by itself.

## No form has checked this

`request.get_json()` gives you whatever the program sent. It may be a list, or
a number, or an object without `body`. Each of these would crash code that
hopes for the best, and a crash is a 500: "our mistake". The right answer is
400: "yours".

```python
data = request.get_json()
name = data.get("name") if isinstance(data, dict) else None
if not isinstance(name, str) or not name.strip():
    abort(400, "name must be a text.")
```

The author of a post is the owner of the token. If the data names another
author, ignore it.

## What leaves the server

Build the dictionary for each answer by hand, field by field. A loop over all
columns would be shorter, and it would send out `password_hash`. It would also
publish every column that somebody adds next year.

An email address is private. Show it only when the user asks about themselves.

Times go out as `isoformat()`: `2026-12-24T12:00:00+00:00`. Every language can
read that.

## Errors in JSON

`abort(404)` in the API would answer with your HTML page. A handler on the
**blueprint** changes that for its own routes:

```python
@bp.errorhandler(HTTPException)
def as_json(error):
    return {"error": error.name, "message": error.description}, error.code
```

All errors from `abort` are kinds of `HTTPException`, from
`werkzeug.exceptions`.

One case is left: `/api/nowhere`. No route matches, so the request never
reaches your blueprint. The handlers for the whole app, in `app/errors.py`,
get it. They can look at `request.path`.

A 401 also says how to identify yourself, in the header `WWW-Authenticate`:
`Basic` for the address that gives tokens. `abort` takes it along:

```python
from werkzeug.datastructures import WWWAuthenticate

abort(401, "Who are you?", www_authenticate=WWWAuthenticate("basic", {"realm": "Shop"}))
```

Your error handler must then pass on the headers of the error, all but its
`Content-Type`: `error.get_headers()` lists them.

## Your turn

- `app/models.py`: `Token` with `token_hash` (64 characters, the primary key),
  `user_id` and `expires` (with a time zone). Make a migration and run it.
- The blueprint `api` in the folder `app/api`, registered with
  `url_prefix="/api"`.
- **Tokens.** `POST /api/tokens` with Basic answers 201 with `token` and
  `expires`, one hour from now. `DELETE /api/tokens` removes the token it was
  sent with, and answers 204.
- **Users.** `GET /api/users/<id>`: `id`, `username`, `about_me`, `last_seen`,
  `followers` and `following` (two numbers), and `email` only for yourself.
- **Posts.** One post: `id`, `body`, `timestamp`, and `author` with `id` and
  `username`.
  - `GET /api/posts/<id>` gives one.
  - `GET /api/posts` gives a page, the newest first: `items`, `page`, `pages`
    and `total`. `?page=` and `?per_page=` choose it. There are 10 to a page,
    and 100 at most.
  - `POST /api/posts` with `{"body": "..."}` answers 201 with the new post, and
    its address in the header `Location`. The body has 1 to 140 characters,
    not only spaces.
- All but `POST /api/tokens` need a token. Without a good one: 401.
- Every error under `/api` is JSON with `error` and `message`.

Press **Run**, get a token with `curl`, and write a post from the terminal.
Look for it on your home page. Then press **Check**. You pass when every test
passes.

## Key points

- The address names the thing, the method says what to do, and the status code
  tells how it went.
- A token stands in for the password, for a short time. Store only its hash.
- A decorator can guard many view functions with one check.
- Trust nothing in the data, and answer 400 when it is wrong.
- Choose each field that leaves the server.

Next: step 16, *Run it like production*, the last step of Microblog.
