"""The list of services to watch. Finished code: read, do not edit."""
from pathlib import Path
from urllib.parse import urlsplit

from watchpost.models import Service


def parse_service(line: str) -> Service:
    """"shop = http://127.0.0.1:8001/health" gives the matching Service."""
    name, equals, address = line.partition("=")
    url = urlsplit(address.strip())
    if not equals or not name.strip() or not url.scheme or not url.hostname:
        raise ValueError(f"not a service: {line!r}")
    return Service(name.strip(), url.scheme, url.hostname, url.port, url.path or "/")


def read_services(path) -> list[Service]:
    lines = (line.strip() for line in Path(path).read_text().splitlines())
    return [parse_service(line) for line in lines if line and not line.startswith("#")]
