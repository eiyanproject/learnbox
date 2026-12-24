---
title: "Microblog 8: followers"
summary: People follow people, which takes a table that connects a table to itself. Six functions are missing, and two of them need more than one table.
order: 8
project: microblog
step: missing
files: [app/social.py, app/__init__.py, app/routes.py, app/templates/user.html, app/templates/_follow.html]
run: flask run
hints:
  - "Connect first: `social` in the last import of `app/__init__.py`, `{% include \"_follow.html\" %}` in `user.html`, then `flask db migrate -m \"followers\"` and `flask db upgrade`. Last, `feed(current_user)` in `index()`."
  - "`is_following` is one line: `return db.session.get(Follow, (user.id, other.id)) is not None`. The follower comes first, as in the class."
  - "`follow` returns early when `user.id == other.id or is_following(user, other)`. Otherwise it adds `Follow(follower_id=user.id, followed_id=other.id)` and commits. `unfollow` gets the row first, and deletes it only when there is one."
  - "`followers_of`: `sa.select(User).join(Follow, Follow.follower_id == User.id).where(Follow.followed_id == user.id).order_by(User.username)`. The join gives each follow its follower's name; the `where` keeps the follows of this one person."
  - "`feed`: first a query for the ids, `followed = sa.select(Follow.followed_id).where(Follow.follower_id == user.id)`. Then `sa.select(Post).where(sa.or_(Post.user_id == user.id, Post.user_id.in_(followed)))`, ordered by `Post.timestamp.desc(), Post.id.desc()`. Return the query itself."
---

## What you'll learn

What makes a social network social is that people are connected. "Ann follows
Ben" is not a fact about Ann alone, nor about Ben. It needs a table of its own,
and questions that go through several tables at once.

Your colleague was here before you. `app/social.py` has the table, the pages
and one function as an example. Six functions are missing.

After this step you can:

- store a connection between any number of people;
- combine two tables with a join;
- use one query inside another;
- say why a change to data needs a POST.

Builds on: step 4, *A real database*, and step 6, *Profile pages*.

This step covers whose posts you see. It does not cover writing them
(step 9, *Posts and pages of results*).

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **many-to-many** | a connection where both sides can have many of the other |
| **association table** | a table whose rows each connect two others |
| **composite key** | a primary key made of several columns |
| **join** | putting rows of two tables side by side where a condition is true |
| **subquery** | a query inside another query |
| **feed** | the posts chosen for you on your home page |
| **partial** | a template for a piece of a page, included in others |

---

## A row for each connection

A post has one author, so a column `user_id` is enough. But Ann can follow
many people, and many can follow her. That is **many-to-many**, and no column
in `user` can hold it.

The answer is a table between them, where each row is one connection:

| follower_id | followed_id | read as |
|---|---|---|
| 1 | 2 | Ann (1) follows Ben (2) |
| 1 | 3 | Ann follows Cat (3) |
| 2 | 1 | Ben follows Ann |

Both columns point at the same table, `user`. The order matters: 1, 2 is not
2, 1. When you write a query here, ask each time: is this person the one who
follows, or the one who is followed?

The primary key is the pair. So the database refuses a second row with the
same two people. `db.session.get` takes such a key as a tuple:

```python
db.session.get(Follow, (1, 2))   # the row, or None
```

## Joining tables

Take a school: students, courses, and a table `Enrolment` with `student_id`
and `course_id`. Who takes course 7? `Enrolment` knows the ids and `Student`
knows the names, so the query needs both:

```python
query = (
    sa.select(Student)
    .join(Enrolment, Enrolment.student_id == Student.id)
    .where(Enrolment.course_id == 7)
    .order_by(Student.name)
)
students = db.session.scalars(query).all()
```

A **join** puts each student beside each of their enrolments. The `where` then
keeps the rows for course 7. What `select` names is what you get back.

> Try it: `print(query)` in `flask shell` shows the SQL that SQLAlchemy writes.
> Read it once for `count_followers`, which your colleague finished.

## A query in a query

A join gives one row for each match. A student with three courses comes out
three times, if nothing narrows it to one course. For a feed that is a trap: a
post by someone with three followers would show three times.

When you only want to know *whether* there is a match, ask that instead:

```python
mine = sa.select(Enrolment.course_id).where(Enrolment.student_id == 5)
news = sa.select(Notice).where(Notice.course_id.in_(mine))
```

`mine` is not run on its own. It becomes a part of the second query, a
**subquery**, and the database does the work in one go. Each notice is asked
once: is your course in this list?

To allow a second reason, join the two with `sa.or_(first, second)`.

Doing this in Python instead would mean loading every post there is, and then
throwing most of them away. With ten posts you would not notice. With a
million, the page would not load.

## Return a query or a list?

`followers_of` returns a list. `feed` returns the query, before it has run.
The caller can then still add to it. In the next step, that is how a page asks
for ten posts instead of all of them.

## Why a button and not a link?

Your colleague's Follow is a form with one button and a hidden CSRF token. A
link would be shorter. But browsers and search engines open links without
asking, some even before you click. And any site could show a "picture" whose
address is `/follow/evil`, which your browser would load with your cookie.

So: GET only looks, and POST changes things.

## Your turn

Connect the file:

- `app/__init__.py`: import `social` at the end, with the others.
- `app/templates/user.html`: `{% include "_follow.html" %}` before the posts.
- Make a migration for the new table, read it and run it.
- `index()` in `app/routes.py` shows the posts of `feed(current_user)`.

Then write the six functions in `app/social.py`:

- `is_following`, `follow`, `unfollow`, `count_following`, `followers_of` and
  `feed`. The text in each says what it must do.

Press **Run**, then **Open app**. Follow susan, and find her posts on your
home page. Then press **Check**. You pass when every test passes.

## Key points

- Many-to-many needs a table of its own, with one row for each connection.
- A join puts two tables side by side; `where` keeps the rows you mean.
- To ask whether something matches, use a subquery with `in_`: a join can give
  the same row several times.
- Let the database choose the rows; do not load everything and sort it out in
  Python.
- GET only looks. What changes data is a POST with a token.

Next: step 9, *Posts and pages of results*, where people write their own.
