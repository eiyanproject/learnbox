---
title: "Microblog 2: templates"
summary: Real pages from HTML templates. One layout for the whole site, and a home page that shows a list of posts.
order: 2
project: microblog
step: build
files: [app/routes.py, app/templates/base.html, app/templates/index.html, app/static/style.css]
run: flask run
hints:
  - "Begin with `index()`: import `render_template` from `flask`, build `user` and `posts`, and return `render_template(\"index.html\", title=\"Home\", user=user, posts=posts)`."
  - "In `base.html`, the title needs a choice: `{% if title %}{{ title }} - Microblog{% else %}Welcome to Microblog{% endif %}`. The place for each page's own content is `{% block content %}{% endblock %}`."
  - "`index.html` starts with `{% extends \"base.html\" %}`. Everything else goes between `{% block content %}` and `{% endblock %}`."
  - "A `for` loop in a template can have an `{% else %}`, which runs when the list is empty: `{% for post in posts %} ... {% else %}<p>No posts yet.</p>{% endfor %}`."
---

## What you'll learn

A page of a web app is HTML with your data in it. Building that text in Python
gets messy fast. A **template** keeps the HTML in its own file, with places
for the values.

After this step you can:

- fill in a template from a view function;
- use a condition and a loop in a template;
- share one layout between all pages;
- explain why text from people cannot break the page.

Builds on: step 1, *A page in the browser*, and Python Beginner's lists and
dictionaries.

This step covers showing data. It does not cover receiving it
(step 3, *Forms*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **Jinja** | the template language Flask uses |
| **tag** | a piece of HTML such as `<h1>`, closed again with `</h1>` |
| **layout** | the parts every page has: the menu, the title, the style |
| **block** | a named place in a layout that each page fills in |
| **static file** | a file sent as it is, such as a style sheet or a picture |
| **escaping** | writing characters such as `<` so that they show as text |
| **mock data** | made-up values, used until the real ones exist |

---

## A template

Templates live in the folder `app/templates`. This one greets someone:

```html
<h1>Welcome back, {{ name }}</h1>
{% if new_messages %}
<p>You have {{ new_messages }} new messages.</p>
{% endif %}
```

There are two kinds of marks:

- `{{ ... }}` shows a value.
- `{% ... %}` does something: `if`, `for`, `block`.

The view function fills it in:

```python
from flask import render_template


@app.route("/hello")
def hello():
    return render_template("hello.html", name="Mary", new_messages=3)
```

Each argument after the file name becomes a name in the template.

A dot works for objects and for dictionaries. `{{ user.username }}` finds
`user["username"]` too. That helps here: you start with dictionaries, and in
step 4 real objects take their place without a change to the template.

## Loops

```html
{% for city in cities %}
<li>{{ city.name }}</li>
{% else %}
<p>No cities yet.</p>
{% endfor %}
```

Each block is closed by name, with `{% endfor %}` or `{% endif %}`. Indents
mean nothing here. The `else` of a loop runs when the list is empty.

## One layout for all pages

Every page needs the same menu and the same style. You write those once, in
`base.html`, and leave a place for the rest:

```html
<body>
  <nav>...</nav>
  {% block content %}{% endblock %}
</body>
```

A page then says which layout it uses, and fills in the block:

```html
{% extends "base.html" %}

{% block content %}
<h1>About us</h1>
{% endblock %}
```

> Try it: put some text in `index.html` outside the block. Where does it show
> up on the page?

## Links that keep working

Do not write addresses by hand. Ask Flask for them:

```html
<a href="{{ url_for('index') }}">Home</a>
<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
```

`url_for` takes the name of the **view function**, not the path. When the path
changes, every link follows. The style sheet is there already: this step
brought `app/static/style.css`.

## Text from people

Suppose someone writes a post with this body:

```html
<script>alert("hello")</script>
```

If it went into the page as it is, every visitor's browser would run it.
Jinja writes `&lt;script&gt;` instead, which shows up as harmless text. This is
**escaping**, and it happens by itself in every `{{ ... }}`.

You can turn it off with `|safe`. Never do that with text people wrote.

## Your turn

- `index()` in `app/routes.py` renders `index.html` with the title `Home`. It
  passes a `user`, a dictionary with a `username`, and `posts`. Make up two or
  three posts, each like this:

  ```python
  {"author": {"username": "John"}, "body": "Beautiful day in Portland!"}
  ```

- `app/templates/base.html` is a whole HTML page:
  - its title is `Home - Microblog` when the title is `Home`, and
    `Welcome to Microblog` when there is no title;
  - it links to `style.css`;
  - it has a `<nav>` with a link to the home page;
  - it has a block for the content.
- `app/templates/index.html` uses that layout. It shows `<h1>Hi, Ann!</h1>` for
  a user named Ann, then each post's author and body. Put each post in
  `<div class="post"><p>...</p></div>` to get the style. With no posts it says
  `No posts yet.`

Press **Run**, then **Open app** to see your page. Then press **Check**. You
pass when every test passes.

## Key points

- `render_template` fills in a file from `app/templates` with the values you
  pass.
- `{{ }}` shows a value, `{% %}` does something, and a loop's `else` is for the
  empty list.
- `extends` and `block` let all pages share one layout.
- Jinja escapes values, so text from people stays text.

Next: step 3, *Forms*, where people send something to your app.
