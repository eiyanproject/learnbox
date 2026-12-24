import pytest
from conftest import ROOT, log_in, make_user, submit

SECRET = "the kettle exploded"
LOG = ROOT / "logs" / "microblog.log"


@pytest.fixture
def people(db):
    return {name: make_user(db, name) for name in ("susan", "mary")}


def break_page(site, monkeypatch, path="/health"):
    """Make the view function of a page crash."""
    name, _ = site.url_map.bind("localhost").match(path)

    def crash():
        raise RuntimeError(SECRET)

    monkeypatch.setitem(site.view_functions, name, crash)


def test_susan_can_take_a_free_name(people, client):
    r = submit(log_in(client, "susan"), "/edit_profile", username="suzy", about_me="")
    assert r.status_code == 302, f"Changing to a name that is free answered {r.status_code}, expected a redirect."


def test_susan_gets_a_message_when_the_name_is_taken(people, client):
    r = submit(log_in(client, "susan"), "/edit_profile", username="mary", about_me="")
    assert r.status_code == 200 and "Please use a different username." in r.text, (
        "A name that someone else has must show the form again, with: Please use a different username."
    )


def test_susan_can_keep_her_own_name(people, client):
    r = submit(log_in(client, "susan"), "/edit_profile", username="susan", about_me="New text")
    assert r.status_code == 302, "Saving a new about_me with the same username must work. Your own name is not taken by someone else."


def test_the_404_page(people, client):
    r = client.get("/no-such-page")
    assert r.status_code == 404, f"A page that does not exist answered {r.status_code}. Return the 404 after the template: return render_template(...), 404."
    assert "There is no such page" in r.text and "Microblog</strong>" in r.text, (
        "The 404 page must say: There is no such page. And it must have the menu of base.html."
    )


def test_the_500_page(site, monkeypatch):
    break_page(site, monkeypatch)
    r = site.test_client().get("/health")
    assert r.status_code == 500, f"A page that crashes answered {r.status_code}, expected 500."
    assert "Something went wrong" in r.text, "The 500 page must say: Something went wrong."
    assert SECRET not in r.text and "Traceback" not in r.text, "The 500 page shows the error to the visitor. That belongs in the log."


def test_the_500_page_works_without_the_database(people, client, site, monkeypatch):
    log_in(client, "susan")

    def no_database(user_id):
        raise RuntimeError("no connection to the database")

    monkeypatch.setattr(site.login_manager, "_user_callback", no_database)
    from flask import g

    g.pop("_login_user", None)
    raw = site.test_client()
    with client.session_transaction() as mine, raw.session_transaction() as other:
        other.update(mine)
    try:
        r = raw.get("/index")
    except RuntimeError:
        pytest.fail("With the database down, the 500 page crashed too. Every template asks who is logged in: return the text of app/static/500.html instead.", pytrace=False)
    assert r.status_code == 500 and "Something went wrong" in r.text, (
        "With the database down, visitors must still get the 500 page. Every template asks who is logged in: return the text of app/static/500.html instead."
    )


def test_the_log_has_the_traceback(site, monkeypatch):
    break_page(site, monkeypatch)
    site.test_client().get("/health")
    assert LOG.exists(), "There is no logs/microblog.log. Add a RotatingFileHandler to app.logger."
    text = LOG.read_text(encoding="utf-8")
    assert "Microblog started" in text, "The log has no line: Microblog started. Set the level to INFO, then app.logger.info(...)."
    assert "Exception on /health" in text and SECRET in text, "The crash is not in logs/microblog.log."
    line = next(x for x in text.splitlines() if "Exception on /health" in x)
    assert "ERROR" in line and line[:2] == "20", f"A log line needs the time and the level. This one is: {line!r}"


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
