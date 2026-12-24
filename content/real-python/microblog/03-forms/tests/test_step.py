import re

from conftest import has, page, submit


def field(html, name):
    tag = re.search(rf'<input[^>]*name="{name}"[^>]*>', html)
    assert tag, f"The login page has no field named {name}. Show it with {{{{ form.{name}() }}}}."
    return tag.group()


def test_the_secret_key_comes_from_the_settings(site):
    config = has("config", "Config")
    assert config.SECRET_KEY == "only-for-the-checks", "Config.SECRET_KEY must use the environment variable SECRET_KEY when it is set."
    assert site.config["SECRET_KEY"] == config.SECRET_KEY, "The app does not use Config yet. Add app.config.from_object(Config)."


def test_the_login_page_shows_the_form(client):
    html = page(client, "/login")
    field(html, "username")
    field(html, "remember_me")
    assert 'type="password"' in field(html, "password"), "The password must be a PasswordField, so the browser hides what is typed."


def test_every_page_links_to_the_login(client):
    html = page(client, "/index")
    assert 'href="/login"' in html, "base.html needs a link to the login page. Use url_for('login')."


def test_a_filled_in_form_goes_to_the_home_page(client):
    r = submit(client, "/login", username="priya", password="secret")
    assert r.status_code == 302, f"Sending the form answered {r.status_code}, expected a redirect (302). Return redirect(url_for('index'))."
    assert r.location in ("/index", "/"), f"The redirect goes to {r.location}, expected the home page."


def test_the_next_page_shows_the_message_once(client):
    html = submit(client, "/login", follow=True, username="priya", password="secret", remember_me="y").text
    want = "Login requested for priya, remember me: True"
    assert want in html, f"After the form, the home page must show: {want}. Use flash(), and show the messages in base.html."
    assert want not in page(client, "/index"), "The message must be gone on the page after that. get_flashed_messages() sees to it."


def test_the_password_is_never_shown(client):
    html = submit(client, "/login", follow=True, username="priya", password="hunter2-secret").text
    assert "hunter2-secret" not in html, "The message shows the password. Leave it out: messages end up on screens and in logs."


def test_an_empty_field_is_explained(client):
    r = submit(client, "/login", username="", password="secret")
    assert r.status_code == 200, f"An empty username answered {r.status_code}, expected the form again (200). Use validate_on_submit()."
    assert "This field is required." in r.text, "The page must say what is wrong. Show form.username.errors next to the field."
    r = submit(client, "/login", username="priya", password="")
    assert "This field is required." in r.text, "The page must also show form.password.errors."


def test_a_form_from_another_site_is_refused(client):
    page(client, "/login")
    r = client.post("/login", data={"username": "priya", "password": "secret"})
    assert r.status_code == 200, "A form without the CSRF token was accepted. LoginForm must be a FlaskForm, checked with validate_on_submit()."
