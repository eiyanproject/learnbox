import re
from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import call, has, log_in, make_user, page, write_post

NOON = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)
POSTS = [
    "I went running this morning",
    "My brother runs a small cafe",
    "Coffee and cake at the cafe",
    "The cake was better than the coffee, but coffee is coffee",
    "Nothing to report today",
]


@pytest.fixture
def ann(db):
    ann = make_user(db, "ann")
    for n, body in enumerate(POSTS):
        write_post(db, ann, body, NOON + timedelta(hours=n))
    return ann


def found(db, text):
    return [p.body for p in db.session.scalars(call("app.search", "search_posts", text))]


def test_other_forms_of_a_word_match(ann, db):
    got = found(db, "run")
    assert set(got) == set(POSTS[:2]), f"Searching for run gave {got}. It must find running and runs: use the english configuration."


def test_all_words_must_be_there(ann, db):
    assert set(found(db, "coffee cake")) == {POSTS[2], POSTS[3]}, "Two words find the posts that have both, in any order."
    assert found(db, "coffee running") == [], "No post has both words, so the answer is empty."


def test_quotes_and_minus(ann, db):
    assert found(db, '"small cafe"') == [POSTS[1]], "Words in quotes must stand side by side. Use websearch_to_tsquery."
    assert found(db, "cafe -coffee") == [POSTS[1]], "A minus sign leaves out posts with that word. Use websearch_to_tsquery."


def test_the_best_match_comes_first(ann, db):
    assert found(db, "coffee") == [POSTS[3], POSTS[2]], "The post that has the word three times must come first. Order by ts_rank, descending."


def test_equal_matches_have_a_fixed_order(ann, db):
    for n in range(3):
        write_post(db, ann, f"Green tea number {n}", NOON)
    assert found(db, "tea") == [f"Green tea number {n}" for n in (2, 1, 0)], "Of equal matches with the same time, the higher id comes first."


@pytest.mark.parametrize("text", ["'", '"', "&", "| !", "a'; DROP TABLE post; --", "(((", "the"])
def test_nothing_that_people_type_is_an_error(ann, db, text):
    try:
        found(db, text)
    except sa.exc.SQLAlchemyError as e:
        pytest.fail(f"Searching for {text!r} stopped with {type(e.__cause__ or e).__name__}. Use websearch_to_tsquery, which reads any text.", pytrace=False)


def test_a_changed_post_is_found_by_its_new_words(ann, db):
    post = db.session.get(has("app.models", "Post"), 5)
    post.body = "A zebra crossed the road"
    db.session.commit()
    assert found(db, "zebra") == [post.body], "After a post changes, its search column must change too. Let PostgreSQL work it out: sa.Computed."


def test_the_database_has_an_index_for_it(ann, db):
    rows = db.session.scalars(sa.text("SELECT indexdef FROM pg_indexes WHERE tablename = 'post'")).all()
    assert any("USING gin" in r for r in rows), 'There is no GIN index on post. Add sa.Index("ix_post_search", "search", postgresql_using="gin").'


def test_the_search_page(ann, client):
    log_in(client, "ann")
    html = page(client, "/search?q=running")
    assert "<b>I went running this morning</b>" in html and "Nothing to report" not in html, "/search?q=running must show the posts that match, and no others."
    home = page(client, "/index")
    assert 'action="/search"' in home and re.search(r'name="q"', home), "The menu needs a form with action=/search and a field named q."


def test_the_pages_of_the_results(ann, client, db, site, monkeypatch):
    monkeypatch.setitem(site.config, "POSTS_PER_PAGE", 1)
    log_in(client, "ann")
    first = page(client, "/search?q=coffee+cake")
    link = re.search(r'href="(/search\?[^"]*page=2[^"]*)"', first)
    assert link and "q=coffee" in link.group(1), "The link to page 2 must keep the search. Pass link={'q': text} to the template."
    second = page(client, link.group(1).replace("&amp;", "&"))
    assert POSTS[2] in second and POSTS[3] not in second, "Page 2 must show the second result."


@pytest.mark.parametrize("path", ["/search", "/search?q=", "/search?q=+++"])
def test_an_empty_search(ann, client, path):
    r = log_in(client, "ann").get(path)
    assert r.status_code == 302 and r.location == "/explore", f"{path} answered {r.status_code}, expected a redirect to /explore."


def test_what_was_typed_is_shown_as_text(ann, client):
    html = page(log_in(client, "ann"), "/search?q=<script>x</script>")
    assert "<script>x" not in html, "What was typed must not work as HTML."


def test_the_search_needs_a_login(ann, client):
    assert client.get("/search?q=tea").status_code == 302, "Without a login, /search must lead to the login page."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
