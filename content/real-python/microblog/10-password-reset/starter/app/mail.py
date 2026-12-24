"""Sending mail.

With MAIL_SERVER set, mail goes to that server. Without it, as on your own
machine, each mail becomes a file in the folder outbox/, and nothing is sent.
"""

import os
import smtplib
from datetime import datetime
from email import policy
from email.message import EmailMessage
from pathlib import Path

from flask import current_app

# Long lines, such as a link, stay in one piece.
POLICY = policy.default.clone(max_line_length=990)


def send_mail(to, subject, text, attachments=()):
    """Send a mail. attachments is a list of (file name, text) pairs."""
    message = EmailMessage(policy=POLICY)
    message["From"] = os.environ.get("MAIL_FROM") or "microblog@localhost"
    message["To"] = to
    message["Subject"] = subject
    message.set_content(text, cte="8bit")
    for name, content in attachments:
        message.add_attachment(content, filename=name, cte="8bit")

    server = os.environ.get("MAIL_SERVER")
    if server:
        with smtplib.SMTP(server, timeout=10) as smtp:
            smtp.send_message(message)
        return
    outbox = Path(current_app.root_path).parent / "outbox"
    outbox.mkdir(exist_ok=True)
    name = f"{datetime.now():%Y%m%d-%H%M%S-%f}.eml"
    (outbox / name).write_bytes(message.as_bytes())
    current_app.logger.info("Mail written to outbox/%s", name)
