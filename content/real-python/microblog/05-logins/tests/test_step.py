import pytest
import sqlalchemy as sa
from conftest import has, page, submit

PASSWORD = "correct horse battery"


@pytest.fixture
def people(db):
    """Two accounts, made without the functions under test."""
    from werkzeug.security import generate_password_hash

    User = has("app.models", "User")
    if not hasattr(User, "password_hash"):
        pytest.fail("The User model has no password_hash column yet.", pytrace=False)
    ann = User(username="ann", email="ann@example.com", password_hash=generate_password_hash(PASSWORD))
    old = User(username="old", email="old@example.com")
    db.session.add_all([ann, old])
    db.session.commit()
    return {"ann": ann, "old": old}


def call(name, *args):
    try:
        return has("app.accounts", name)(*args)
    except NotImplementedError:
        pytest.fail(f"{name}() in app/accounts.py is still to be written.", pytrace=False)


def log_in(client, username="ann", password=PASSWORD, path="/login", follow=False):
    return submit(client, path, follow=follow, username=username, password=password)


def test_set_password_stores_a_hash(people):
    from werkzeug.security import check_password_hash

    user = people["old"]
    call("set_password", user, "blue elephant")
    assert user.password_hash, "set_password() must fill in user.password_hash."
    assert "blue elephant" not in user.password_hash, "The password itself was stored. Store generate_password_hash(password)."
    assert check_password_hash(user.password_hash, "blue elephant"), "The stored hash does not belong to the password."


def test_password_matches(people):
    assert call("password_matches", people["ann"], PASSWORD) is True, "The right password must give True."
    assert call("password_matches", people["ann"], "wrong") is False, "A wrong password must give False."
    assert call("password_matches", None, PASSWORD) is False, "Without a user (None) the answer is False, not an error."
    assert call("password_matches", people["old"], "") is False, "A user without a password_hash can never log in: return False."


def test_find_user(people):
    found = call("find_user", "ann")
    assert found is not None and found.id == people["ann"].id, "find_user('ann') must return the user named ann."
    assert call("find_user", "nobody") is None, "find_user() must return None when there is no such user."


@pytest.mark.parametrize("target", ["/index", "/", "/index?page=2"])
def test_safe_next_allows_pages_of_this_site(target):
    assert call("safe_next", target) == target, f"{target!r} is a page of this site, so safe_next() must return it."


@pytest.mark.parametrize("target", [None, "", "https://evil.example/", "//evil.example/", "/\\evil.example", "index", "javascript:alert(1)"])
def test_safe_next_refuses_other_sites(target):
    got = call("safe_next", target)
    assert got is None, f"safe_next({target!r}) returned {got!r}, expected None: a browser could leave the site with it."


def test_create_account(people, db):
    from werkzeug.security import check_password_hash

    User = has("app.models", "User")
    call("create_account", "zoe", "zoe@example.com", "purple window")
    db.session.rollback()  # only what was committed is left
    zoe = db.session.scalar(sa.select(User).where(User.username == "zoe"))
    assert zoe is not None, "create_account() did not save the user. Add it to db.session, then commit."
    assert zoe.email == "zoe@example.com", f"The email is {zoe.email!r}, expected 'zoe@example.com'."
    assert zoe.password_hash and check_password_hash(zoe.password_hash, "purple window"), "The new user's password was not set."


def test_registering_in_the_browser(people, client):
    form = {"username": "zoe", "email": "zoe@example.com", "password": "purple window", "password2": "purple window"}
    r = submit(client, "/register", **form)
    taken = submit(client, "/register", **{**form, "username": "ann", "email": "other@example.com"})
    assert r.status_code == 302 and r.location == "/login", f"Registering answered {r.status_code}, expected a redirect to /login."
    assert "Please use a different username." in taken.text, "A username that is taken must be refused, with: Please use a different username."
    assert log_in(client, "zoe", "purple window").location in ("/index", "/"), "A new user must be able to log in."


def test_the_home_page_needs_a_login(people, client):
    r = client.get("/index")
    assert r.status_code == 302 and r.location.startswith("/login"), (
        "Without a login, /index must send the browser to the login page. Add @login_required, and set login_manager.login_view."
    )


def test_logging_in_and_out(people, client):
    r = log_in(client)
    assert r.status_code == 302, f"The right password answered {r.status_code}, expected a redirect."
    html = page(client, "/index")
    assert "Hi, ann!" in html, "The home page must greet the person who logged in. Use current_user in index.html."
    assert 'href="/logout"' in html and 'href="/login"' not in html, "Once logged in, the menu shows Log out instead of Log in."
    client.get("/logout")
    assert client.get("/index").status_code == 302, "After /logout the home page must need a login again."
    assert 'href="/login"' in page(client, "/login"), "Logged out, the menu shows Log in again."


def test_a_wrong_password_and_an_unknown_name_look_the_same(people, client):
    wrong = log_in(client, password="wrong", follow=True).text
    unknown = log_in(client, username="nobody", follow=True).text
    for html in (wrong, unknown):
        assert "Wrong username or password" in html, "A failed login must show: Wrong username or password."
    assert client.get("/index").status_code == 302, "A failed login must not log anyone in."


def test_the_login_goes_back_to_the_page_you_wanted(people, client):
    assert log_in(client, path="/login?next=/index%3Fpage%3D2").location == "/index?page=2", "After the login, go to the page in ?next=."
    client.get("/logout")
    got = log_in(client, path="/login?next=https://evil.example/").location
    assert "evil" not in got, f"The login sent the browser to {got}. Check ?next= with safe_next()."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
