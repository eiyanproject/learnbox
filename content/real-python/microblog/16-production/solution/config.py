import os

PRODUCTION = os.environ.get("APP_ENV") == "production"


class Config:
    PRODUCTION = PRODUCTION
    # The second value is for your own machine only. In production there is
    # none, and create_app() stops.
    SECRET_KEY = os.environ.get("SECRET_KEY") or (None if PRODUCTION else "only-for-development")
    # No second value here: without a database the app should stop at once.
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    REDIS_URL = os.environ.get("REDIS_URL") or "unix:///run/redis/redis-server.sock"
    # The names this app answers to, with commas between them. Links in mails
    # are made from the name in the request, so a false one must not get in.
    TRUSTED_HOSTS = [h.strip() for h in os.environ.get("TRUSTED_HOSTS", "").split(",") if h.strip()] or None
    # Other sites' forms do not get the cookie.
    SESSION_COOKIE_SAMESITE = "Lax"
    POSTS_PER_PAGE = 10
