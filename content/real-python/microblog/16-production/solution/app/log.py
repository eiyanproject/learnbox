"""The app's log: a file on your own machine, JSON on standard output in
production, where the system collects it."""

import json
import logging
import sys
import time
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flask import g, request
from flask.logging import default_handler


class JsonFormatter(logging.Formatter):
    """One log record as one line of JSON."""

    def format(self, record):
        line = {
            "ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname.lower(),
            "msg": record.getMessage(),
            "svc": "microblog",
            **getattr(record, "fields", {}),
        }
        if record.exc_info:
            # json.dumps turns the line breaks into \n, so it stays one line.
            line["error"] = self.formatException(record.exc_info)
        return json.dumps(line, ensure_ascii=False)


def start_log(app):
    if app.config["PRODUCTION"]:
        log_requests(app)
    # Every app of this package has the same logger. A second handler would
    # write each line twice.
    if any(getattr(h, "microblog", False) for h in app.logger.handlers):
        return
    if app.config["PRODUCTION"]:
        # Flask's own handler would write everything again, and not as JSON.
        app.logger.removeHandler(default_handler)
        handler = to_output()
    else:
        handler = to_file(app)
    handler.microblog = True
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    # Not a second time through Python's root logger.
    app.logger.propagate = False
    app.logger.info("Microblog started")


def to_output():
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    return handler


def to_file(app):
    folder = Path(app.root_path).parent / "logs"
    folder.mkdir(exist_ok=True)
    # At 1 MB the file is put aside and a new one begins; three old ones stay.
    handler = RotatingFileHandler(folder / "microblog.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    return handler


def log_requests(app):
    """One line for every request."""

    @app.before_request
    def start_clock():
        g.started = time.perf_counter()

    @app.after_request
    def write_line(response):
        fields = {
            "method": request.method,
            # The route and not the address: /reset_password/<token>. A real
            # token in the log would open an account.
            "route": request.url_rule.rule if request.url_rule else "none",
            "status": response.status_code,
            "ms": round((time.perf_counter() - g.get("started", time.perf_counter())) * 1000, 1),
        }
        app.logger.info("request", extra={"fields": fields})
        return response
