from conftest import has, page


def test_microblog_py_gives_the_flask_command_the_app(site):
    assert has("microblog", "app") is site, "microblog.py must import `app` from the app package: from app import app"


def test_the_home_page_says_hello(client):
    assert page(client, "/") == "Hello, World!", "The page at / must be exactly: Hello, World!"


def test_index_is_the_same_page(client):
    assert page(client, "/index") == page(client, "/"), "/index and / must show the same page. One function can have two routes."


def test_health_answers_with_json(client):
    r = client.get("/health")
    assert r.status_code == 200, f"GET /health answered {r.status_code}, expected 200. Is there a route for it?"
    assert r.is_json, f"/health must answer with JSON, got {r.mimetype}. Return a dictionary from the function."
    assert r.json == {"status": "ok"}, f'/health answered {r.json}, expected {{"status": "ok"}}'


def test_an_unknown_page_is_not_found(client):
    code = client.get("/no-such-page").status_code
    assert code == 404, f"/no-such-page answered {code}, expected 404. A route must not catch every path."
