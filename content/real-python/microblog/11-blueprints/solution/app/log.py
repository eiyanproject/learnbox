"""The app's log file."""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def start_log(app):
    # Every app of this package has the same logger. A second handler would
    # write each line twice.
    if any(isinstance(h, RotatingFileHandler) for h in app.logger.handlers):
        return
    folder = Path(app.root_path).parent / "logs"
    folder.mkdir(exist_ok=True)
    # At 1 MB the file is put aside and a new one begins; three old ones stay.
    handler = RotatingFileHandler(folder / "microblog.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info("Microblog started")
