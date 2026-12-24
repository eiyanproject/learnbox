import re
import shutil

import pytest
import sqlalchemy as sa
from conftest import ROOT, flask_app, has, load, log_in, make_user, page, submit, token, write_post

ENDPOINTS = {
    "/login": "auth.login",
    "/logout": "auth.logout",
    "/register": "auth.register",
    "/reset_password": "auth.reset_request",
    "/reset_password/abc": "auth.reset_password",
    "/index": "main.index",
    "/explore": "main.explore",
    "/user/ann": "main.user",
    "/edit_profile": "main.edit_profile",
    "/health": "main.health",
    "/user/ann/followers": "main.followers",
}


def new_app(**settings):
    """An app of its own from the learner's create_app()."""
    create_app = has("app", "create_app")
    config = type("Other", (has("config", "Config"),), settings)
    return create_app(config)


def test_the_app_comes_from_a_function(site):
    from flask import Flask

    made = new_app(POSTS_PER_PAGE=3)
    assert isinstance(made, Flask), "create_app() must return the app."
    assert made is not site, "create_app() must make a new app each time."
    assert made.config["POSTS_PER_PAGE"] == 3, "create_app(config_class) must load the settings from the class it is given."
    assert site.config["POSTS_PER_PAGE"] != 3, "The settings of one app changed another one."


def test_the_package_has_no_app_any_more():
    has("app", "create_app")
    assert not hasattr(load("app"), "app"), "app/__init__.py still makes a variable `app`. Make it inside create_app()."
    assert hasattr(load("microblog"), "app"), "microblog.py must have: app = create_app()"


@pytest.mark.parametrize("path", ENDPOINTS)
def test_each_page_is_in_its_blueprint(site, path):
    from werkzeug.exceptions import HTTPException

    try:
        got, _ = site.url_map.bind("localhost").match(path)
    except HTTPException:
        pytest.fail(f"{path} has no route any more. Every address must stay the same.", pytrace=False)
    assert got == ENDPOINTS[path], f"The endpoint of {path} is {got}, expected {ENDPOINTS[path]}."


def test_the_error_pages_have_a_blueprint(site):
    assert "errors" in site.blueprints, "The error pages must be in a blueprint named errors."


def test_the_old_files_are_gone():
    left = [name for name in ("app/routes.py", "app/forms.py") if (ROOT / name).exists()]
    assert not left, f"{' and '.join(left)} must be gone. Move what is left in it, then: git rm {' '.join(left)}"


@pytest.mark.parametrize(
    "module, names",
    [
        ("app.accounts", ["set_password", "password_matches", "find_user", "safe_next", "create_account", "load_user"]),
        ("app.passwords", ["make_token", "user_from_token", "send_reset_mail", "request_reset", "change_password"]),
        ("app.social", ["Follow", "is_following", "follow", "unfollow", "count_followers", "count_following", "followers_of", "feed"]),
    ],
)
def test_the_working_files_have_no_pages(site, module, names):
    for name in names:
        has(module, name)
    file = module.replace(".", "/") + ".py"
    code = (ROOT / file).read_text(encoding="utf-8")
    assert ".route(" not in code and "FlaskForm" not in code, f"{file} still has pages or forms in it. Move them to a blueprint."


def test_accounts_still_work(db, client):
    form = {"username": "zoe", "email": "zoe@example.com", "password": "purple window", "password2": "purple window"}
    assert submit(client, "/register", **form).location == "/login", "Registering must lead to the login page."
    log_in(client, "zoe", "purple window")
    client.get("/logout")
    r = client.get("/index")
    assert r.status_code == 302 and r.location.startswith("/login"), "Without a login, /index must lead to /login. Set login_manager.login_view to auth.login."


def test_posts_and_people_still_work(db, client):
    ann, ben = make_user(db, "ann"), make_user(db, "ben", about_me="Tea, please")
    write_post(db, ben, "From ben")
    log_in(client, "ann")
    assert submit(client, "/index", body="From ann").status_code == 302, "Writing a post must lead back to the home page."
    assert "From ben" in page(client, "/explore"), "/explore must show everyone's posts."
    html = page(client, "/user/ben")
    assert "Tea, please" in html, "The profile must show about_me."
    client.post("/follow/ben", data={"csrf_token": token(html)})
    home = page(client, "/index")
    assert "From ben" in home and "From ann" in home, "After following ben, the home page must show both posts."
    assert "ann" in page(client, "/user/ben/followers"), "/user/ben/followers must list ann."
    assert submit(client, "/edit_profile", username="ben", about_me="").status_code == 200, "A name that is taken must still be refused."
    assert submit(client, "/edit_profile", username="ann", about_me="Hi").location == "/user/ann", "Saving the profile must lead to it."
    assert db.session.get(has("app.models", "User"), ann.id).last_seen, "last_seen is not set any more. In a blueprint the hook is before_app_request."


def test_resetting_a_password_still_works(db, client):
    shutil.rmtree(ROOT / "outbox", ignore_errors=True)
    make_user(db, "ann")
    submit(client, "/reset_password", email="ann@example.com")
    mails = list((ROOT / "outbox").glob("*.eml"))
    assert len(mails) == 1, "Asking for a new password must write one mail to outbox/."
    link = re.search(r"/reset_password/\S+", mails[0].read_text(encoding="utf-8")).group()
    assert submit(client, link, password="purple window", password2="purple window").location == "/login", "The link in the mail must still work."
    log_in(client, "ann", "purple window")


def test_the_error_pages_still_work(db, client, site, monkeypatch):
    r = client.get("/nowhere")
    assert r.status_code == 404 and "There is no such page" in r.text, "Your 404 page is not used. In a blueprint, the decorator is app_errorhandler."
    endpoint, _ = site.url_map.bind("localhost").match("/health")
    monkeypatch.setitem(site.view_functions, endpoint, lambda: 1 / 0)
    r = site.test_client().get("/health")
    assert r.status_code == 500 and "Something went wrong" in r.text, "Your 500 page is not used."


def test_two_apps_log_each_line_once():
    apps = [new_app(), new_app()]
    log = ROOT / "logs" / "microblog.log"
    before = log.read_text(encoding="utf-8").count("Only once, please") if log.exists() else 0
    apps[0].logger.info("Only once, please")
    count = log.read_text(encoding="utf-8").count("Only once, please") - before
    assert count == 1, f"With two apps, a line is in the log {count} times. start_log must add its handler only when there is none."


def test_seed_still_works(db):
    load("seed").main()
    count = db.session.scalar(sa.select(sa.func.count()).select_from(has("app.models", "User")))
    assert count == 3, f"seed.py made {count} users, expected 3. Outside a request, take the app from microblog.py."


def test_the_migrations_match_the_models(tables):
    assert flask_app()  # building the tables compares the two
