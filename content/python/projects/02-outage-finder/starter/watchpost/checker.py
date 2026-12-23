"""Checks one service by connecting to it. Finished code: read, do not edit."""
import socket
import time
from datetime import datetime

from watchpost.models import CheckResult, Status
from watchpost.tools import retry


def greeting(port):
    """Connect and return the service's first bytes. It always says hello."""
    with socket.create_connection(("127.0.0.1", port), timeout=1) as conn:
        data = conn.recv(100)
    if not data:
        raise ConnectionError("the service hung up without a word")
    return data


def check_service(name, port):
    """Check a service, giving it three chances to answer."""
    patient_greeting = retry(times=3, on=OSError, delay=0.05)(greeting)
    when = datetime.now().replace(microsecond=0)
    start = time.perf_counter()
    try:
        patient_greeting(port)
    except OSError:  # ConnectionError is a kind of OSError
        return CheckResult(when, name, Status.DOWN)
    ms = round((time.perf_counter() - start) * 1000)
    return CheckResult(when, name, Status.UP, ms)
