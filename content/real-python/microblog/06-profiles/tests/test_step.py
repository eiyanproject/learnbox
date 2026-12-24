from datetime import datetime, timedelta, timezone

import pytest
from conftest import has, log_in, make_user, page, submit, write_post


@pytest.fixture
def people(db):
    ann = make_user(db, "ann", about_me="I like <b>tea</b>")
    old = make_user(db, "old")
    write_post(db, ann, "The kettle is on.")
    write_post(db, old, "Nobody reads this.")
    return {"ann": ann, "old": old}


def test_a_profile_page_shows_the_person_and_their_posts(people, client):
    log_in(client, "old")
    html = page(client, "/user/ann")
    assert "<h1>ann</h1>" in html, "The profile page needs the username in an <h1>."
    assert "The kettle is on." in html, "The profile page must show the person's posts."
    assert "Nobody reads this." not in html, "The profile page of ann shows a post by someone else. Use where(Post.user_id == ...)."


def test_about_me_is_shown_as_text(people, client):
    html = page(log_in(client, "old"), "/user/ann")
    assert "tea" in html, "The profile page must show about_me."
    assert "<b>tea</b>" not in html, "HTML that a person typed must not work as HTML. Leave out |safe."


def test_someone_with_an_empty_profile(people, client):
    html = page(log_in(client, "ann"), "/user/old")
    assert "None" not in html, "old has no about_me and no last_seen, and the page says None. Put {% if %} around them."


def test_an_unknown_name_is_a_404(people, client):
    r = log_in(client, "ann").get("/user/nobody")
    assert r.status_code == 404, f"/user/nobody answered {r.status_code}, expected 404. Call abort(404) when there is no such user."


@pytest.mark.parametrize("path", ["/user/ann", "/edit_profile"])
def test_the_pages_need_a_login(people, client, path):
    r = client.get(path)
    assert r.status_code == 302 and r.location.startswith("/login"), f"Without a login, {path} must lead to the login page. Add @login_required."


def test_last_seen_follows_every_visit(people, client, db):
    log_in(client, "ann")
    people["ann"].last_seen = datetime.now(timezone.utc) - timedelta(days=3)
    db.session.commit()
    page(client, "/index")
    seen = people["ann"].last_seen
    assert seen is not None and datetime.now(timezone.utc) - seen < timedelta(minutes=1), (
        "Opening a page must set last_seen to the time now. Use @app.before_request, and commit."
    )
    assert "Last seen" in page(client, "/user/ann"), "The profile page must show: Last seen."


def test_visitors_without_a_login_still_see_the_login_page(people, client):
    page(client, "/login")


def test_editing_your_profile(people, client, db):
    log_in(client, "ann")
    html = page(client, "/edit_profile")
    assert 'value="ann"' in html and "I like" in html, "The form must start with what is stored: EditProfileForm(obj=current_user)."
    r = submit(client, "/edit_profile", username="anna", about_me="Coffee now")
    assert r.status_code == 302, f"Saving the form answered {r.status_code}, expected a redirect."
    ann = db.session.get(has("app.models", "User"), 1)
    assert (ann.username, ann.about_me) == ("anna", "Coffee now"), f"Saved: {ann.username!r}, {ann.about_me!r}. Set both on current_user, then commit."


def test_a_text_that_is_too_long_is_refused(people, client):
    r = submit(log_in(client, "ann"), "/edit_profile", username="ann", about_me="x" * 141)
    assert r.status_code == 200, "about_me has room for 140 characters. The form must refuse 141: Length(max=140)."


def test_links_to_the_profiles(people, client):
    log_in(client, "ann")
    assert 'href="/user/ann"' in page(client, "/edit_profile"), "The menu needs a link to your own profile."
    assert 'href="/user/old"' in page(client, "/index"), "On the home page, the name of a post's author must be a link to the profile."
    assert 'href="/edit_profile"' in page(client, "/user/ann"), "Your own profile needs a link to /edit_profile."
    assert 'href="/edit_profile"' not in page(client, "/user/old"), "Someone else's profile must not offer you to edit it."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
