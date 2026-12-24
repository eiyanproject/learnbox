---
title: "Microblog 9: posts and pages of results"
summary: People write posts, and long lists are cut into pages. You also find out why two posts with the same time can upset a list.
order: 9
project: microblog
step: build
files: [app/routes.py, app/forms.py, config.py, app/templates/index.html, app/templates/_posts.html, app/templates/explore.html, app/templates/user.html, app/templates/base.html]
run: flask run
hints:
  - "`PostForm` has `body = TextAreaField(\"Say something\", validators=[DataRequired(), Length(max=140)])` and `submit`. `index()` needs `methods=[\"GET\", \"POST\"]` on **both** of its routes."
  - "When the form is good: `db.session.add(Post(body=form.body.data, author=current_user))`, commit, flash, and `return redirect(url_for(\"index\"))`."
  - "One page of any query: `db.paginate(query, per_page=app.config[\"POSTS_PER_PAGE\"], error_out=False)`. It reads `?page=` by itself. Put that in a function of its own, since three pages need it."
  - "In `_posts.html`, `posts` is what `db.paginate` returned. You can loop over it, and it has `has_prev`, `prev_num`, `has_next` and `next_num`. A link: `{% if posts.has_next %}<a href=\"{{ url_for(request.endpoint, page=posts.next_num) }}\">Older posts</a>{% endif %}`."
  - "The link on a profile needs the username as well. Pass `link={\"username\": person.username}` to the template, and write `url_for(request.endpoint, page=posts.next_num, **(link or {}))`."
---

## What you'll learn

At last people can write. As soon as they do, there is a new problem: a list
that never stops growing. A page with every post ever written gets slower each
day. So lists are cut into pages, and that has a trap most people meet only
when real data arrives.

After this step you can:

- save what a person writes, and show it at once;
- load ten rows of a million, instead of all of them;
- share one piece of a page between three pages;
- put a list in an order that never changes by itself.

Builds on: step 3, *Forms*, and step 8, *Followers*.

This step covers lists of posts. It does not cover searching in them
(step 12, *Search*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **pagination** | cutting a long list into pages |
| **offset** | how many rows to skip before the first one you want |
| **limit** | how many rows to return at most |
| **tie** | two rows that are equal in what you sort by |
| **partial** | a template for a piece of a page, included in others |
| **endpoint** | Flask's name for a route: the name of its view function |

---

## A form on the home page

The home page becomes a form and a list. The pattern is the one from step 3:
show with GET, send with POST, and after a good POST, redirect. This is why it
matters here: without the redirect, a reload would post the same text again.

The author never comes from the form. Anyone can change what a form sends, so
the author is `current_user`. The rule holds for everything the server already
knows: do not ask the browser for it.

## Ten rows at a time

The database can skip and stop:

```sql
SELECT * FROM post ORDER BY timestamp DESC LIMIT 10 OFFSET 20;
```

This is page 3: skip 20 rows, then return 10. Flask-SQLAlchemy writes this for
you, and reads the number of the page from `?page=` in the address:

```python
books = db.paginate(query, per_page=10, error_out=False)
```

It takes the query, before it has run. That is why `feed` returns one.
The answer is a page of results:

| Name | What it is |
|---|---|
| `for book in books` | the rows of this page |
| `books.has_next`, `books.has_prev` | whether there is another page |
| `books.next_num`, `books.prev_num` | its number |

`error_out=False` gives an empty page for `?page=99`. Without it, that is a
404. For `?page=abc` you get page 1.

How many posts fit on a page is a setting: `POSTS_PER_PAGE` in `config.py`.
Your code reads it with `app.config["POSTS_PER_PAGE"]`, so the tests can use 2
instead of 10.

## The trap: equal rows

Sort five posts by time, and suppose they have the same time. A script may
have saved them together. In which order do they come?

In **any** order. SQL promises only what you ask for. PostgreSQL may give one
order for page 1 and another for page 2. Then a post shows on both pages, and
another on neither.

The cure is a second thing to sort by that is never equal. The `id` is:

```python
.order_by(Post.timestamp.desc(), Post.id.desc())
```

Do this for every list that has pages.

> Try it: `seed.py` gives each post its own time, so all looks well. Which
> real cases can you think of where two rows get the same time?

## One piece, three pages

Home, Explore and each profile show a list of posts with the same links. Write
it once, in a **partial** named `_posts.html`, and include it:

```html
{% include "_posts.html" %}
```

It sees the variables of the page that includes it.

The links must lead to the same kind of page, with another number.
`request.endpoint` is the name of the view function that is answering now, so
one line fits all three:

```html
<a href="{{ url_for(request.endpoint, page=posts.next_num) }}">Older posts</a>
```

`url_for` puts what the route does not have, here `page`, after a `?`.

A profile's route has a part of its own, the username. Without it, `url_for`
raises an error. So the view function hands over what the links need, and the
partial adds it with `**`, which spreads a dictionary into named arguments:

```html
url_for(request.endpoint, page=posts.next_num, **(link or {}))
```

On the other pages `link` is missing, and `(link or {})` gives an empty
dictionary.

## Your turn

- `config.py`: `POSTS_PER_PAGE = 10`.
- `app/forms.py`: `PostForm` with `body` and `submit`. The body is required,
  and has 140 characters at most.
- `app/routes.py`:
  - `index()` shows the form, and saves a post by the person who is logged in.
    Then it redirects to the home page;
  - `explore()` at `/explore`, for people who are logged in, shows the posts
    of everyone;
  - these two and the profile show one page of posts, from `?page=`, the
    newest first. Of two posts with the same time, the higher id comes first.
- `app/templates/_posts.html`: the posts, with a link to each author, and the
  links `Newer posts` and `Older posts`, only when there is such a page.
- Use it in `index.html`, `user.html` and the new `explore.html`.
- `base.html`: a link to `/explore`.

Press **Run**, then **Open app**, and write something. Set `POSTS_PER_PAGE` to
2 for a moment to see the links work. Then press **Check**. You pass when
every test passes.

## Key points

- The author is `current_user`, never a value from the form.
- `db.paginate` loads one page of a query, by `LIMIT` and `OFFSET`.
- Sort by something that is never equal at the end, or posts repeat and vanish
  between pages.
- A partial holds a piece that several pages share.

Next: step 10, *Password reset*, where the app sends its first mail.
