---
title: "Microblog 12: search"
summary: People search for "run" and expect to find "running". PostgreSQL knows how, and an index keeps it fast.
order: 12
project: microblog
step: build
files: [app/models.py, app/search.py, app/main/routes.py, app/templates/search.html, app/templates/base.html]
run: flask run
hints:
  - "The column goes in `Post`: `search: so.Mapped[str] = so.mapped_column(TSVECTOR, sa.Computed(\"to_tsvector('english', body)\", persisted=True), deferred=True)`, with `from sqlalchemy.dialects.postgresql import TSVECTOR`."
  - "The index stands in the class too: `__table_args__ = (sa.Index(\"ix_post_search\", \"search\", postgresql_using=\"gin\"),)`. The comma at the end makes it a tuple. Then make a migration, read it and run it."
  - "`search_posts` begins with `wanted = websearch_to_tsquery(\"english\", text)`, from the same `postgresql` package. The condition: `Post.search.op(\"@@\")(wanted)`."
  - "The order has three parts: `.order_by(sa.func.ts_rank(Post.search, wanted).desc(), Post.timestamp.desc(), Post.id.desc())`."
  - "The view function reads `text = request.args.get(\"q\", \"\").strip()`. When it is empty, redirect to `main.explore`. Otherwise render `search.html` with `posts=one_page(search_posts(text))` and `link={\"q\": text}`."
---

## What you'll learn

With a thousand posts, nobody finds anything by turning pages. This step adds
a search box. The first idea, looking for the letters in each post, turns out
slow and not very good. Databases have something better, and you have one.

After this step you can:

- say why `LIKE` is not enough for a search;
- let PostgreSQL turn text into searchable words;
- keep a column up to date without any code;
- use an index made for the inside of a value;
- build a form that uses GET.

Builds on: step 4, *A real database*, and step 9, *Posts and pages of results*.

This step covers searching in English. PostgreSQL has rules for about 30
languages, but none for Japanese or Chinese without an extension.

## Chapter 0: the words in this step

| Term | Meaning |
|---|---|
| **full-text search** | finding texts by their words, not by their letters |
| **stem** | the part of a word that its forms share: *run* for *running* and *runs* |
| **stop word** | a word too common to search for, such as *the* |
| **generated column** | a column the database works out from others |
| **GIN index** | an index from each word to the rows that have it |
| **rank** | a number that says how well a row matches |
| **operator** | a sign such as `=`; PostgreSQL has more of them, `@@` is one |

---

## Why not look for the letters?

SQL can compare text with a pattern: `body LIKE '%run%'`. It has three
problems:

- It finds *trunk* and *prune*, but not *ran*, and for *running* it misses
  *runs*.
- It reads every post for every search. A normal index is sorted by the start
  of the text, so it does not help to find something in the middle.
- It cannot say which post fits best.

## Words instead of letters

PostgreSQL can turn a text into its words:

```sql
SELECT to_tsvector('english', 'The cats are running to the cafe');
-- 'cafe':7 'cat':2 'run':4
```

The stop words are gone, and each word is cut down to its **stem**. The
numbers are the places in the text.

What a person types is turned into a question in the same way, and `@@` asks
whether the two match:

```sql
SELECT to_tsvector('english', 'The cats are running')
       @@ websearch_to_tsquery('english', 'cat runs');
-- true
```

`websearch_to_tsquery` reads what people type into search boxes. Words in
quotes must stand side by side, and a minus sign means "without". It never
fails, whatever arrives.

> Try it: run both in `psql microblog`. Then try `'english'` against
> `'simple'` with the same text. What is the difference?

## A column that fills itself

Turning every post into words for each search would be slow again. So store
the result beside the text. But then someone must update it whenever the text
changes, and code forgets.

The database does not. A **generated column** has a formula instead of a value.
Take a shop, where the total follows from two others:

```python
total: so.Mapped[int] = so.mapped_column(sa.Computed("price * amount", persisted=True))
```

PostgreSQL works it out for each new row and after each change, also for the
rows that exist already. You can never write to it. `persisted=True` means the
result is stored.

For the search, the formula is `to_tsvector('english', body)` and the type is
`TSVECTOR`. `deferred=True` tells SQLAlchemy not to load the column with every
post: no page shows it.

## An index for the inside

A normal index answers "which row has this value?". Here the question is
"which rows have this word in them?". A **GIN index** is like the index at the
end of a book: for each word, the list of pages.

```python
class Recipe(db.Model):
    ...
    __table_args__ = (sa.Index("ix_recipe_words", "words", postgresql_using="gin"),)
```

`__table_args__` holds what belongs to the whole table and not to a column.

With an index, the search takes about as long for a million posts as for a
thousand.

## The best first

`ts_rank(vector, query)` gives a number: higher when the words come up more
often. SQLAlchemy has no name for it, and needs none. `sa.func` calls any
function of the database:

```python
sa.func.ts_rank(Recipe.words, wanted).desc()
```

An operator without a name goes through `op`:

```python
Recipe.words.op("@@")(wanted)
```

Many posts will have the same rank. You know from step 9 what a list needs
then.

What people type travels to the database apart from the SQL, as a value.
SQLAlchemy does this for you. Never build SQL by joining strings with what
someone typed: that is **SQL injection**, and it lets strangers run their own
commands.

## A form that only looks

The search form changes nothing, so it uses GET. The words then stand in the
address, `/search?q=tea`. People can bookmark it, share it and go back to it.

GET is what a form does without `method`. It needs no CSRF token, and no form
class. This is all:

```html
<form action="{{ url_for('main.search') }}">
  <input type="search" name="q" aria-label="Search" placeholder="Search">
</form>
```

The view function reads it with `request.args.get("q", "")`. The second value
is for an address without `?q=`.

The links to more results must keep the words. You built the place for that in
step 9: `link`.

## Your turn

- `app/models.py`: `Post` gets the generated column `search` and a GIN index
  on it. Make a migration, read it and run it.
- `app/search.py`: `search_posts(text)` returns a **query** for the posts that
  match. The best match comes first, then the newest, then the higher id.
- `search()` in the blueprint `main`, at `/search`, for people who are logged
  in. It shows one page of results. With nothing to search for, it redirects
  to `/explore`.
- `app/templates/search.html`: a heading with the words, and the posts.
- `base.html`: the search form in the menu, for people who are logged in or
  for everyone.

Press **Run**, then **Open app**. Write a few posts, and search for another
form of one of the words. Then press **Check**. You pass when every test
passes.

## Key points

- Full-text search compares the stems of words, not letters.
- A generated column is always up to date, because the database fills it.
- A GIN index leads from a word to the rows that have it.
- Sort by rank first, and by something that is never equal last.
- A form that only looks uses GET, and its words stand in the address.

Next: step 13, *Private messages*, where not everyone may see everything.
