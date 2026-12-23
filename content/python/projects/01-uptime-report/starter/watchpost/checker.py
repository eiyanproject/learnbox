"""Checks one service by connecting to it. Finished code: read, do not edit."""
import socket
import time
from datetime import datetime


def check_service(service):
    """Connect to the service and return a result dictionary."""
    start = time.perf_counter()
    try:
        # A connection that opens within a second means the service is up.
        with socket.create_connection((service["host"], service["port"]), timeout=1):
            status = "up"
    except OSError:  # refused, timed out, no such host...
        status = "down"
    ms = round((time.perf_counter() - start) * 1000)
    when = datetime.now().strftime("%Y-%m-%d %H:%M")
    return {"when": when, "service": service["name"], "status": status, "ms": ms}
