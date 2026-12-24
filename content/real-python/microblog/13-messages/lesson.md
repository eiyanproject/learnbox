---
title: "Microblog 13: private messages"
summary: Messages between two people, a number in the menu that updates by itself, and the most common security hole on the web. Five functions are missing.
order: 13
project: microblog
step: missing
files: [app/messages.py, app/__init__.py, app/main/routes.py, app/templates/base.html, app/templates/user.html, app/static/notify.js]
run: flask run
hints:
  - "Connect first: in `create_app()`, `from app.messages import bp as messages_bp` and `app.register_blueprint(messages_bp)`. Then `flask db migrate -m \"private messages\"` and `flask db upgrade`."
  - "`unread_count`: `sa.select(sa.func.count()).select_from(Message).where(Message.recipient_id == user.id, Message.read_at.is_(None))`, handed to `db.session.scalar`. Write `is_(None)`, because `== None` upsets linters and `is None` is worked out by Python, not by the database."
  - "`find_message`: get the message with `db.session.get(Message, message_id)`. Return `None` when it is `None`, or when `user.id not in (message.sender_id, message.recipient_id)`."
  - "`mark_read` returns early when `message.recipient_id != user.id or message.read_at is not None`. Otherwise it sets `message.read_at = datetime.now(timezone.utc)` and commits."
  - "The menu: `<a href=\"{{ url_for('messages.messages') }}\">Messages <b id=\"unread\" data-url=\"{{ url_for('messages.unread') }}\">{{ unread_count(current_user) or \"\" }}</b></a>`. In the hook: `if current_user.is_authenticated and request.endpoint != \"messages.unread\":`."
---

## What you'll learn

Until now, everyone who logs in may see every page. Private messages change
that: whether you may see one depends on *which* one it is. Forgetting this
check is among the most common holes in real web apps, and no test finds it
unless somebody thinks of it.

`app/messages.py` is a blueprint of its own, as your colleague left it. The
table and the pages are finished, and five functions are missing.

After this step you can:

- check whether a person may see this one row;
- have two foreign keys to the same table;
- count in the database, and ask for "no value" in a query;
- update a piece of a page without loading it again;
- find what a new feature changes in the old ones.

Builds on: step 8, *Followers*, and step 11, *Blueprints*.

This step covers a number that updates every ten seconds. It does not cover a
connection that stays open.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **authentication** | finding out who someone is: the login |
| **authorization** | deciding what this person may do or see |
| **IDOR** | a hole where changing a number in the address shows someone else's data |
| **badge** | the small number beside a word in the menu |
| **polling** | asking again and again whether something is new |
| **JavaScript** | the language that runs in the browser |

---

## Two keys to one table

A message has a sender and a recipient, and both are users:

```python
sender_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
recipient_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True)
```

With one key to a table, SQLAlchemy knows how `post.author` finds its user.
With two it cannot, so each relationship names its own: `foreign_keys=`.

`read_at` holds the time when the message was opened. It is empty until then.
A column `read` with true and false would say less: a time answers *whether*
and *when*.

## May this person see this row?

The address of a message is `/messages/17`. What does a curious person do?
They try 16.

`@login_required` does not help: the curious person is logged in. That was
**authentication**, who you are. What is missing is **authorization**, what
you may see. This hole has a name, IDOR, and it has exposed bank statements,
medical files and photos.

So the check belongs in the one function that gets the message, and every page
uses that function. `find_message` returns the message, or `None` when it is
not yours.

What should the page answer to the curious person? "Not allowed" would say
that message 16 exists. With `None` in both cases, the page says 404 for both,
and tells nothing.

> Try it: send a message as susan to john. Log in as mary in a private window,
> and try its address. Do this for every page you ever write that has an id in
> its address.

## Counting, and "no value"

The number of unread messages stands on every page, so it has to be quick to
work out. Let the database count, as `count_followers` does. Loading all
messages to call `len()` would do the same work a hundred times over.

In SQL, nothing equals NULL, not even NULL. `read_at = NULL` is never true.
The right question is `read_at IS NULL`, and SQLAlchemy writes it like this:

```python
sa.select(Parcel).where(Parcel.delivered_at.is_(None))
```

## A page that updates itself

Open a page and leave it. A message arrives, and the page does not know. A
page is a finished text: it changes when the browser asks again.

`static/notify.js` does that for one small piece. Every ten seconds it asks
`/messages/unread` and gets JSON back, `{"unread": 2}`. It puts the number in
the element with the id `unread`. This is **polling**.

You do not need to know JavaScript for this course. But read the file once: it
has ten lines of work, and you will recognise most of it. It learns the
address from the element itself:

```html
<b id="unread" data-url="{{ url_for('messages.unread') }}">...</b>
```

So the address stands in one place, and `url_for` writes it. The page loads
the script on its last lines:

```html
<script src="{{ url_for('static', filename='notify.js') }}"></script>
```

## What the new thing does to the old

A feature can be right by itself and still break another. Think: which code
runs before every request? Your hook from step 6 sets `last_seen`.

Now each open tab sends a request every ten seconds, all night. Everyone with
a forgotten tab looks awake. Nothing crashes, and no error is logged. The page
is wrong, and only somebody who thinks about it notices.

`request.endpoint` tells the hook which view function will answer.

## Your turn

Connect the file:

- `app/__init__.py`: register the blueprint in `create_app()`.
- Make a migration for the new table, read it and run it.
- `user.html`: a link `Send a message` on other people's profiles. The view
  function is `messages.send`, and it takes `username`.
- `base.html`, for people who are logged in: a link to `/messages`, with the
  number in an element with `id="unread"` and `data-url`, and `notify.js`.
- The hook in `app/main/routes.py` leaves out the endpoint `messages.unread`.

Then write the five functions in `app/messages.py`:

- `send_message`, `inbox`, `unread_count`, `find_message` and `mark_read`.

Press **Run**, then **Open app**. Use a second person in a private window, and
write to yourself. Wait ten seconds for the number. Then press **Check**. You
pass when every test passes.

## Key points

- A login says who someone is. For each row, ask as well whether this person
  may see it.
- Put that check where the row is fetched, and answer 404 for both cases.
- `is_(None)` asks for rows without a value; the database does the counting.
- Polling asks again and again, so the answer must be small.
- After adding a feature, look for what it changes in the old ones.

Next: step 14, *Background jobs*, where an upgrade has broken something.
