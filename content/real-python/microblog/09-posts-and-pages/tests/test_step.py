import re
from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import has, log_in, make_user, page, submit, write_post

NOON = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)


@pytest.fixture
def people(db, site, monkeypatch):
    if "POSTS_PER_PAGE" not in site.config:
        pytest.fail("config.py has no POSTS_PER_PAGE yet.", pytrace=False)
    monkeypatch.setitem(site.config, "POSTS_PER_PAGE", 2)
    return {name: make_user(db, name) for name in ("ann", "ben")}


def shown(html):
    """The numbers of the posts on a page, in order."""
    return [int(n) for n in re.findall(r"Post number (\d+)", html)]


def many(db, author, count, step=timedelta(hours=1)):
    for n in range(1, count + 1):
        write_post(db, author, f"Post number {n}", NOON + n * step)


def test_the_setting(site):
    size = site.config.get("POSTS_PER_PAGE")
    assert isinstance(size, int) and size > 0, "config.py needs POSTS_PER_PAGE, a whole number such as 10."


def test_writing_a_post(people, client, db):
    log_in(client, "ann")
    r = submit(client, "/index", body="Hello from the form")
    assert r.status_code == 302, f"Sending a post answered {r.status_code}, expected a redirect, so that a reload does not post it again."
    posts = db.session.scalars(sa.select(has("app.models", "Post"))).all()
    assert [(p.body, p.author.username) for p in posts] == [("Hello from the form", "ann")], "The post must be saved, with the person who is logged in as its author."
    assert "Hello from the form" in page(client, "/index"), "Your home page must show your new post."


@pytest.mark.parametrize("body", ["", "   ", "x" * 141])
def test_posts_that_are_refused(people, client, db, body):
    r = submit(log_in(client, "ann"), "/index", body=body)
    assert r.status_code == 200, f"A post of {len(body)} characters, {body[:5]!r}, must show the form again. It needs text, 140 characters at most."
    assert not db.session.scalar(sa.select(has("app.models", "Post"))), "The refused post was saved anyway."


def test_explore_shows_everyone(people, client, db):
    write_post(db, people["ben"], "From ben")
    log_in(client, "ann")
    assert "From ben" in page(client, "/explore"), "/explore shows the posts of all people."
    assert "From ben" not in page(client, "/index"), "The home page still shows only your feed."
    assert 'href="/explore"' in page(client, "/index"), "The menu needs a link to /explore."


@pytest.mark.parametrize("path", ["/index", "/explore", "/user/ann"])
def test_the_pages_of_a_list(people, client, db, path):
    many(db, people["ann"], 5)
    log_in(client, "ann")
    got = [shown(page(client, f"{path}?page={n}")) for n in (1, 2, 3)]
    assert got == [[5, 4], [3, 2], [1]], f"With 2 posts to a page and 5 posts, {path} shows {got}, expected [5, 4], [3, 2] and [1]."
    assert shown(page(client, path)) == [5, 4], f"{path} without ?page= is page 1."


@pytest.mark.parametrize("path", ["/index", "/explore", "/user/ann"])
def test_the_links_between_pages(people, client, db, path):
    many(db, people["ann"], 5)
    log_in(client, "ann")
    first, middle, last = (page(client, f"{path}?page={n}") for n in (1, 2, 3))
    assert f'href="{path}?page=2"' in first and "Newer posts" not in first, f"The first page of {path} links to page 2 as Older posts, and has no Newer posts."
    assert f'href="{path}?page=1"' in middle and f'href="{path}?page=3"' in middle, f"Page 2 of {path} links to pages 1 and 3."
    assert f'href="{path}?page=2"' in last and "Older posts" not in last, f"The last page of {path} links back to page 2, and has no Older posts."


@pytest.mark.parametrize("path", ["/index", "/explore", "/user/ann"])
def test_posts_with_the_same_time(people, client, db, path):
    many(db, people["ann"], 5, step=timedelta(0))
    log_in(client, "ann")
    got = [n for p in (1, 2, 3) for n in shown(page(client, f"{path}?page={p}"))]
    assert got == [5, 4, 3, 2, 1], f"Five posts with the same time give {got} on the pages of {path}. Order by timestamp, then by id."


@pytest.mark.parametrize("number", ["99", "0", "-1", "abc"])
def test_a_page_number_that_makes_no_sense(people, client, number):
    r = log_in(client, "ann").get(f"/explore?page={number}")
    assert r.status_code == 200, f"/explore?page={number} answered {r.status_code}, expected a page. Use error_out=False."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
