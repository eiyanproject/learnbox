"""Runs the jobs from the queue, one after the other. Start it beside the app:

    python worker.py

Ctrl+C stops it. Restart it after a change in the code: it does not notice.
"""

from rq import Worker

from app.exports import queue
from microblog import app

if __name__ == "__main__":
    # The jobs use the database and the settings, as the pages do.
    with app.app_context():
        Worker([queue()]).work()
