from datetime import datetime, timedelta, timezone

import pytest
import sqlalchemy as sa
from conftest import PASSWORD, has, log_in, make_user, write_post

NOON = datetime(2026, 12, 24, 12, tzinfo=timezone.utc)


@pytest.fixture
def people(db, site):
    if not any(str(rule).startswith("/api/") for rule in site.url_map.iter_rules()):
        pytest.fail("There is no address under /api yet. Register the blueprint api with url_prefix=\"/api\".", pytrace=False)
    return [make_user(db, "ann", about_me="Tea"), make_user(db, "ben")]


def get_token(client, name="ann", password=PASSWORD):
    return client.post("/api/tokens", auth=(name, password))


@pytest.fixture
def api(people, client):
    """Sends requests to /api with ann's token."""
    r = get_token(client)
    if r.status_code != 201 or not (r.json or {}).get("token"):
        pytest.fail(f"POST /api/tokens with ann's password answered {r.status_code}, expected 201 and a token.", pytrace=False)
    client.token = r.json["token"]

    def ask(method, path, **more):
        return client.open("/api" + path, method=method, headers={"Authorization": f"Bearer {client.token}"}, **more)

    return ask


def is_error(r, code):
    assert r.status_code == code, f"{r.request.method} {r.request.path} answered {r.status_code}, expected {code}."
    assert r.is_json and {"error", "message"} <= set(r.json), f"{r.request.path} must answer {code} with JSON that has error and message, not HTML."


def test_a_token_for_a_password(people, client):
    r = get_token(client)
    assert r.status_code == 201, f"POST /api/tokens answered {r.status_code}, expected 201, created."
    left = datetime.fromisoformat(r.json["expires"]) - datetime.now(timezone.utc)
    assert timedelta(minutes=55) < left <= timedelta(hours=1), "expires must be one hour from now, as text from isoformat()."
    assert r.json["token"] != get_token(client).json["token"], "Each request must give a new token. Use secrets.token_urlsafe(32)."


@pytest.mark.parametrize("name, password", [("ann", "wrong"), ("nobody", PASSWORD), ("ann", "")])
def test_no_token_without_the_right_password(people, client, name, password):
    is_error(get_token(client, name, password), 401)


def test_no_token_without_a_password_at_all(people, client):
    r = client.post("/api/tokens")
    is_error(r, 401)
    assert "Basic" in r.headers.get("WWW-Authenticate", ""), "A 401 says how to identify yourself, in the header WWW-Authenticate."


def test_the_database_does_not_know_the_token(people, client, db):
    token = get_token(client).json["token"]
    row = db.session.scalar(sa.select(has("app.models", "Token")))
    assert row is not None, "The token must be saved in the table of the model Token."
    assert all(token not in str(getattr(row, c.name)) for c in row.__table__.columns), "The token itself is in the database. Store its SHA-256 hash."


@pytest.mark.parametrize("path", ["/api/posts", "/api/users/1", "/api/posts/1"])
def test_nothing_without_a_token(people, client, path):
    is_error(client.get(path), 401)
    for value in ("Bearer nonsense", "Bearer", "Basic nonsense", "nonsense"):
        is_error(client.get(path, headers={"Authorization": value}), 401)


def test_the_cookie_of_the_web_pages_does_not_count(people, client):
    log_in(client, "ann")
    is_error(client.post("/api/posts", json={"body": "From another site"}), 401)


def test_a_token_expires(api, db):
    db.session.execute(sa.update(has("app.models", "Token")).values(expires=datetime.now(timezone.utc) - timedelta(seconds=1)))
    db.session.commit()
    is_error(api("GET", "/posts"), 401)


def test_giving_a_token_back(api):
    assert api("DELETE", "/tokens").status_code == 204, "DELETE /api/tokens must answer 204, done, with nothing to show."
    is_error(api("GET", "/posts"), 401)


def test_a_user(api, db, people):
    db.session.add(has("app.social", "Follow")(follower_id=people[1].id, followed_id=people[0].id))
    db.session.commit()
    ann = api("GET", "/users/1").json
    want = {"id": 1, "username": "ann", "about_me": "Tea", "followers": 1, "following": 0, "email": "ann@example.com"}
    got = {k: ann.get(k) for k in want}
    assert got == want, f"/api/users/1 gave {got}, expected {want}."
    assert "password_hash" not in ann, "The password hash must never leave the server."
    ben = api("GET", "/users/2").json
    assert ben["username"] == "ben" and ben["last_seen"] is None, "ben was never seen: last_seen must be null, not an error."
    assert "email" not in ben, "Only your own email address may be shown. This is ben's, and ann asks."
    is_error(api("GET", "/users/999"), 404)


def test_a_post(api, db, people):
    write_post(db, people[1], "Hello", NOON)
    r = api("GET", "/posts/1")
    want = {"id": 1, "body": "Hello", "author": {"id": 2, "username": "ben"}}
    assert {k: r.json.get(k) for k in want} == want, f"/api/posts/1 gave {r.json}, expected {want} and a timestamp."
    assert datetime.fromisoformat(r.json["timestamp"]) == NOON, "timestamp must be the post's time, from isoformat()."
    is_error(api("GET", "/posts/999"), 404)


def test_a_list_of_posts(api, db, people):
    for n in range(1, 6):
        write_post(db, people[0], f"Post {n}", NOON + timedelta(hours=n))
    data = api("GET", "/posts?per_page=2&page=2").json
    assert [p["body"] for p in data["items"]] == ["Post 3", "Post 2"], "Page 2 with 2 to a page holds posts 3 and 2: the newest first."
    assert (data["page"], data["pages"], data["total"]) == (2, 3, 5), f"page, pages and total must be 2, 3 and 5, not {data['page']}, {data['pages']}, {data['total']}."
    assert len(api("GET", "/posts").json["items"]) == 5, "Without per_page there are 10 to a page."


def test_a_page_has_a_largest_size(api, db, people):
    Post = has("app.models", "Post")
    db.session.add_all(Post(body=str(n), user_id=1) for n in range(120))
    db.session.commit()
    got = len(api("GET", "/posts?per_page=100000").json["items"])
    assert got == 100, f"per_page=100000 gave {got} posts. Allow 100 at most: max_per_page=100."


@pytest.mark.parametrize("size", ["0", "-5", "abc"])
def test_a_page_size_that_makes_no_sense(api, size):
    r = api("GET", f"/posts?per_page={size}")
    assert r.status_code in (200, 400), f"per_page={size} answered {r.status_code}. Answer with a page, or with 400."


def test_writing_a_post(api, db):
    r = api("POST", "/posts", json={"body": "From a program", "author": {"id": 2}, "user_id": 2})
    assert r.status_code == 201, f"POST /api/posts answered {r.status_code}, expected 201, created."
    assert r.json["body"] == "From a program" and r.json["author"]["username"] == "ann", "The answer must be the new post. Its author is the owner of the token, whatever was sent."
    assert r.headers.get("Location", "").endswith(f"/api/posts/{r.json['id']}"), "The header Location must hold the address of the new post."
    db.session.rollback()
    assert db.session.get(has("app.models", "Post"), r.json["id"]) is not None, "The post was not saved. Commit it."


@pytest.mark.parametrize("data", [{}, {"body": ""}, {"body": "   "}, {"body": "x" * 141}, {"body": 5}, {"body": None}, ["body"], "body"])
def test_a_post_that_is_refused(api, db, data):
    is_error(api("POST", "/posts", json=data), 400)
    assert not db.session.scalar(sa.select(has("app.models", "Post"))), "The refused post was saved anyway."


def test_a_request_that_is_not_json(api):
    is_error(api("POST", "/posts", data="{oops", content_type="application/json"), 400)


def test_errors_speak_the_right_language(api, client):
    is_error(api("GET", "/nowhere"), 404)
    r = client.get("/nowhere")
    assert r.status_code == 404 and "There is no such page" in r.text, "Web pages keep their HTML error page."


def test_the_migrations_match_the_models(tables):
    pass  # building the tables compares the two
