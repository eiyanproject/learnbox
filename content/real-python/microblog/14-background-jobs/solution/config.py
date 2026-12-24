import os


class Config:
    # A real server sets SECRET_KEY itself; the second value is for your own machine.
    SECRET_KEY = os.environ.get("SECRET_KEY") or "only-for-development"
    # No second value here: without a database the app should stop at once.
    SQLALCHEMY_DATABASE_URI = os.environ["DATABASE_URL"]
    REDIS_URL = os.environ.get("REDIS_URL") or "unix:///run/redis/redis-server.sock"
    POSTS_PER_PAGE = 10
