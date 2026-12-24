---
title: "Microblog 1: a page in the browser"
summary: Start a web app from an empty folder. Your browser asks for a page, and a Python function of yours answers.
order: 1
project: microblog
step: build
files: [microblog.py, app/__init__.py, app/routes.py]
run: flask run
hints:
  - "Start with `app/__init__.py`: import `Flask` from `flask`, then create `app = Flask(__name__)`. The last line of the file imports the routes: `from app import routes`."
  - "`app/routes.py` begins with `from app import app`. Then each page is a function with `@app.route(\"...\")` on the line before it. What the function returns is the page."
  - "One function can have two routes: put `@app.route(\"/\")` and `@app.route(\"/index\")` on two lines, one after the other, before `def index():`."
  - "`microblog.py` has one line: `from app import app`. `health()` returns a dictionary: `return {\"status\": \"ok\"}`."
---

## What you'll learn

A web app is a program that waits for a browser to ask it something. In this
course you build one from an empty folder: **Microblog**, a small social
network. This first step gets one page from your own code into your browser.

After this step you can:

- say what happens between typing an address and seeing a page;
- create a Flask app in a package of several files;
- connect a path such as `/index` to a Python function;
- start the app, open it, and read its log.

Builds on: Python Beginner, above all *Functions* and *Dictionaries*.

This step covers pages of plain text. It does not cover HTML
(step 2, *Templates*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **port** | a number that says which program on a machine is meant; this app has 5000 |
| **circular import** | two files that import each other |
| **JSON** | text that holds data, in a form most languages can read |
| **log** | the lines a program prints about what it is doing |
| **repository** | a folder whose history Git keeps |

---

## How this course works

You keep **one codebase** for the whole app. What you write here is still
there in the next step, as in a real job.

- **Files** lists every file in the project, and makes new ones.
- **Run** starts the app in the terminal. It keeps running, and restarts by
  itself when you save a file. `Ctrl+C` stops it.
- **Open app** shows the running app in a new tab.
- **Check** runs the hidden tests of this step.
- **Catch up** gives you finished code for all earlier steps, if you ever get
  lost. Your own version stays on a Git branch.

The project is a Git repository already. After each step, save your work:

```bash
git add -A
git commit -m "Show a first page"
```

Git asks for your name the first time, and prints the two commands to set it.

## From an address to a page

This is what happens when you open `http://192.168.0.116:5000/index`:

```text
browser                                 your app
   |  GET /index                           |
   | ------------------------------------> |  which function belongs to /index?
   |                                       |  call index()
   |  200 OK, "Hello, World!"              |
   | <------------------------------------ |
```

The browser sends a **request** to the machine `192.168.0.116`, to port 5000.
The path is `/index`. The server finds the function for that path, calls it,
and sends back what it returns.

Listening on a port and reading requests is the same work in every web app.
**Flask** does that work. You write the functions.

## The app is a package

You could write a small Flask app in one file. A real one grows, so this one
begins as a package, the folder `app`:

```text
microblog.py         the file the flask command loads
app/__init__.py      creates the app
app/routes.py        the pages
```

`app/__init__.py` runs when something imports the package. It creates the
Flask object:

```python
from flask import Flask

app = Flask(__name__)

from app import routes
```

`__name__` is the name of the package. Flask uses it to find the files that
belong to the app.

The last import looks out of place. It is there because `routes.py` needs
`app`, and `__init__.py` needs the routes: a circular import. With the import
at the end, `app` exists by the time `routes.py` asks for it.

> Try it: once your app works, move that last line to the top of the file and
> read the error in the terminal. Then move it back.

## A route

A route connects a path to a function:

```python
from app import app


@app.route("/time")
def show_time():
    return "It is late."
```

The line with `@` is a **decorator**. It hands the function under it to Flask,
which remembers: for `/time`, call `show_time`. You never call the function
yourself.

A function can have several routes, one line for each. If it returns a string,
the string is the page. If it returns a dictionary, Flask sends it as JSON,
which other programs read.

## When something goes wrong

When the app starts, Flask prints a red warning about a *development server*.
That is fine here: it means this way of starting is for building, not for the
public. A later step deals with that.

The terminal shows one line for each request:

```text
192.168.0.10 - - [24/Dec/2026 10:12:01] "GET /index HTTP/1.1" 200 -
192.168.0.10 - - [24/Dec/2026 10:12:09] "GET /indx HTTP/1.1" 404 -
```

- **404**: no route has that path. Look for a typing mistake.
- **500**: your function stopped with an error. The traceback is in the
  terminal, and its last line is the reason.
- **The page does not load at all**: the app is not running. Look at the
  terminal.

## Your turn

Write the three files:

- `microblog.py` imports `app` from the package.
- `app/__init__.py` creates the Flask object `app`, then imports the routes.
- `app/routes.py` has two functions:
  - `index()` answers both `/` and `/index` with the text `Hello, World!`.
  - `health()` answers `/health` with the dictionary `{"status": "ok"}`.
    Real servers have such a page, so a monitor can ask whether they work.

Press **Run**, then **Open app** to see your page. Then press **Check**. You
pass when every test passes.

## Key points

- A browser sends a request, a server sends a response. The path says which
  page.
- The package creates `app` first and imports the routes last.
- `@app.route(path)` makes the function under it answer that path.
- The terminal shows each request with its status code, and the traceback of
  every crash.

Next: step 2, *Templates*, where the page becomes real HTML.
