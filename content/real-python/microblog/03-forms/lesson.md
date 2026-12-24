---
title: "Microblog 3: forms"
summary: A login form that checks what people type, explains mistakes and refuses requests from other sites.
order: 3
project: microblog
step: build
files: [config.py, app/__init__.py, app/forms.py, app/routes.py, app/templates/login.html, app/templates/base.html]
run: flask run
hints:
  - "`config.py` holds a class: `SECRET_KEY = os.environ.get(\"SECRET_KEY\") or \"only-for-development\"`. In `app/__init__.py`, add `from config import Config` and, after `app` is created, `app.config.from_object(Config)`."
  - "`LoginForm` is a class with `FlaskForm` as its base. Each field is an attribute: `username = StringField(\"Username\", validators=[DataRequired()])`."
  - "The view function needs both methods: `@app.route(\"/login\", methods=[\"GET\", \"POST\"])`. Inside: make the form, then `if form.validate_on_submit():` with `flash(...)` and `return redirect(url_for(\"index\"))`. After the `if`, render the template."
  - "In `login.html` the form is `<form method=\"post\" novalidate>`, and its first line is `{{ form.hidden_tag() }}`. Errors: `{% for error in form.username.errors %}{{ error }}{% endfor %}`."
  - "In `base.html`, before the content block: `{% for message in get_flashed_messages() %}<p class=\"message\">{{ message }}</p>{% endfor %}`."
---

## What you'll learn

So far the app only shows things. A form lets people send something back, and
then your code must be careful: what arrives may be empty, wrong or not from
your page at all.

After this step you can:

- describe a form as a Python class;
- handle showing a form and receiving it in one view function;
- tell people what they got wrong;
- keep settings outside the code, and explain what a CSRF token is for.

Builds on: step 2, *Templates*, and Python Beginner's *Classes*.

This step covers the form itself. The login does not check a password yet
(step 5, *Logins*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **GET** | the kind of request that asks for a page |
| **POST** | the kind of request that sends something, such as a form |
| **field** | one thing to fill in, such as the username |
| **validator** | a rule a field has to meet |
| **flash message** | a short message that shows on the next page, once |
| **environment variable** | a setting the system hands to a program when it starts |
| **secret key** | a value only the server knows, used to sign data it hands out |
| **CSRF** | another site making your browser send a request you did not mean |
| **token** | a random value that proves where something came from |

---

## A form is a class

The library Flask-WTF turns a class into a form:

```python
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField, SubmitField
from wtforms.validators import DataRequired


class TicketForm(FlaskForm):
    name = StringField("Your name", validators=[DataRequired()])
    seats = IntegerField("Seats")
    submit = SubmitField("Order")
```

There is a class for each kind of field. `PasswordField` hides what is typed,
and `BooleanField` is a box to tick. `DataRequired` refuses an empty field.

In the template, each field can write its own HTML:

```html
<form method="post" novalidate>
  {{ form.hidden_tag() }}
  <p>{{ form.name.label }}<br> {{ form.name() }}</p>
  <p>{{ form.submit() }}</p>
</form>
```

`novalidate` tells the browser to leave the checking to your app. That way you
see your own messages while you build. A server must always check for itself,
because a request does not have to come from a browser.

## One function, two requests

The browser asks for the form with GET and sends it with POST. One view
function handles both:

```python
@app.route("/order", methods=["GET", "POST"])
def order():
    form = TicketForm()
    if form.validate_on_submit():
        flash(f"{form.seats.data} seats for {form.name.data}")
        return redirect(url_for("index"))
    return render_template("order.html", title="Order", form=form)
```

`validate_on_submit()` is `False` for a GET. For a POST it runs the
validators, and it is `True` only when all of them agree. Then `form.name.data`
is what was typed.

If a rule is broken, the function goes on to the last line and shows the form
again. This time `form.name.errors` is a list of messages to show beside the
field.

## Why redirect?

After a good POST, the function sends a redirect: a response that says "now
get this other page". Without it, the browser would still be on the POST.
Reloading the page would send the form a second time, and order the tickets
twice.

> Try it: once your form works, open the browser's developer tools (F12) and
> its Network tab. Send the form and find the 302, then the GET after it.

## Messages for the next page

`flash("...")` keeps a message until the next page is shown. The layout picks
it up, so it works on every page:

```html
{% for message in get_flashed_messages() %}
<p class="message">{{ message }}</p>
{% endfor %}
```

## Settings, and the secret key

Flask keeps the message in a **cookie**, signed with a secret key so nobody can
change it. The key is a setting, and settings go in a file of their own:

```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "only-for-development"
```

On a real server the key comes from an environment variable. The code is
shared, often in public. A secret in the code would be shared with it.

`app.config.from_object(Config)` makes the app use the class.

## A request you did not mean

Suppose you are logged in, and then visit a bad site. That page could hold a
hidden form that posts to *your* app. The browser would send your cookie along,
and the app would think it was you. This attack is called **CSRF**.

`form.hidden_tag()` adds a hidden field with a random token. Only your own
pages know it. `validate_on_submit()` refuses a form without the right token,
so you get this protection by using `FlaskForm`.

## Your turn

- `config.py`: a class `Config` with `SECRET_KEY`, from the environment
  variable of that name, or a value of your own when it is not set.
- `app/__init__.py`: make the app use `Config`.
- `app/forms.py`: a class `LoginForm` with the fields `username`, `password`,
  `remember_me` and `submit`. The first two are required.
- `app/templates/login.html`: the form, with the errors of `username` and
  `password` beside them. `class="error"` makes them red.
- `login()` in `app/routes.py`, at `/login`. When the form is good, it flashes
  `Login requested for priya, remember me: True`, with the values from the
  form, and redirects to the home page.
- `app/templates/base.html`: a link to the login page in the menu, and the
  flash messages before the content.

Press **Run**, then **Open app** and try the form, also with an empty field.
Then press **Check**. You pass when every test passes.

## Key points

- A form is a class, and each field is an attribute with its rules.
- `validate_on_submit()` is true only for a POST that meets every rule.
- After a good POST, redirect, so that a reload sends nothing twice.
- Secrets come from the environment, not from the code.
- The hidden token proves that the form came from your own page.

Next: step 4, *A real database*, where users and posts are kept.
