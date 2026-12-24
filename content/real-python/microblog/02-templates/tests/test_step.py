import re

import pytest
from conftest import page

POSTS = [
    {"author": {"username": "Zoe"}, "body": "first words"},
    {"author": {"username": "Omar"}, "body": "more words"},
    {"author": {"username": "Zoe"}, "body": "last words"},
]


def render(site, name="index.html", **values):
    """Fill in one of the learner's templates with the test's own values."""
    from flask import render_template
    from jinja2 import TemplateNotFound

    with site.test_request_context("/"):
        try:
            return render_template(name, **values)
        except TemplateNotFound as e:
            pytest.fail(f"There is no template {e.name} in app/templates yet.", pytrace=False)


def title(html):
    found = re.search(r"<title>(.*?)</title>", html, re.S)
    return " ".join(found.group(1).split()) if found else None


def test_the_home_page_uses_the_template(client):
    html = page(client, "/index")
    assert "</html>" in html, "The home page is not a whole HTML page yet. Return render_template(...) from index()."
    assert title(html) == "Home - Microblog", f"The page's title is {title(html)!r}, expected 'Home - Microblog'. Pass title=\"Home\"."


def test_a_page_without_a_title_gets_the_general_one(site):
    got = title(render(site, "base.html"))
    assert got == "Welcome to Microblog", f"base.html without a title shows {got!r}, expected 'Welcome to Microblog'."


def test_the_greeting_uses_the_name_it_is_given(site):
    html = render(site, user={"username": "Priya"}, posts=[])
    assert re.search(r"<h1>\s*Hi, Priya!\s*</h1>", html), "index.html must show <h1>Hi, Priya!</h1> when user.username is Priya."


def test_every_post_is_shown_in_order(site):
    html = render(site, user={"username": "Priya"}, posts=POSTS)
    at = [html.find(p["body"]) for p in POSTS]
    assert -1 not in at, "index.html must show the body of every post it is given. Use {% for post in posts %}."
    assert at == sorted(at), "The posts must be in the order of the list."
    assert html.count("Zoe") == 2 and html.count("Omar") == 1, "Each post must show its author's username once."


def test_no_posts_shows_a_line_instead(site):
    assert "No posts yet." in render(site, user={"username": "Priya"}, posts=[]), "With an empty list, index.html must say: No posts yet."
    assert "No posts yet." not in render(site, user={"username": "Priya"}, posts=POSTS), "With posts, 'No posts yet.' must not show."


def test_index_uses_the_layout_of_base_html(site, client):
    html = page(client, "/")
    assert html.count("<html") == 1 and "<nav" in html, 'index.html must start with {% extends "base.html" %}, and base.html needs a <nav>.'
    nav = html[html.find("<nav") : html.find("</nav>")]
    assert 'href="/index"' in nav or 'href="/"' in nav, "The <nav> in base.html needs a link to the home page. Use url_for('index')."
    assert "/static/style.css" in html, "base.html must link to static/style.css, so the page gets its look."


def test_text_from_people_cannot_become_html(site):
    html = render(site, user={"username": "Priya"}, posts=[{"author": {"username": "Eve"}, "body": "<script>alert(1)</script>"}])
    assert "<script>alert(1)" not in html, "A post's text became part of the page's code. Do not use |safe on what people write."
