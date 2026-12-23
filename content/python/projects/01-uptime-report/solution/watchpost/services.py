"""The list of services to watch, read from a text file."""


def parse_service(line):
    """Turn one line of the services file into a dictionary.

    "shop = 127.0.0.1:8001" gives
    {"name": "shop", "host": "127.0.0.1", "port": 8001}

    Spaces around each part do not matter. The port is an int.
    Raise ValueError when the line has no "=", when the address has no ":",
    when the name or the host is empty, or when the port is not a number.

    Practises: Beginner 4, Strings, and Beginner 10, Errors and exceptions.
    """
    if "=" not in line:
        raise ValueError(f"no '=' in {line!r}")
    name, address = line.split("=", 1)
    if ":" not in address:
        raise ValueError(f"no ':' in {line!r}")
    host, port = address.split(":", 1)
    name, host = name.strip(), host.strip()
    if not name or not host:
        raise ValueError(f"name or host missing in {line!r}")
    # int() ignores spaces and raises ValueError itself for "80a".
    return {"name": name, "host": host, "port": int(port)}


def read_services(path):
    """Read every service in the file. Blank lines and # comments are skipped."""
    services = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                services.append(parse_service(line))
    return services
