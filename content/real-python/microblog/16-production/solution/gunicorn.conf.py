"""How gunicorn runs the app. It reads this file by itself:

    gunicorn microblog:app
"""

bind = "0.0.0.0:5000"
workers = 2  # processes: if one crashes, the other answers
threads = 4  # requests each process handles at the same time
timeout = 30  # seconds after which a stuck worker is replaced
