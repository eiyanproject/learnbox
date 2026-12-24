import os


class Config:
    # A real server sets SECRET_KEY itself; the second value is for your own machine.
    SECRET_KEY = os.environ.get("SECRET_KEY") or "only-for-development"
