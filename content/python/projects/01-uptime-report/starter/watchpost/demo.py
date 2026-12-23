"""Pretend services on this machine, so there is something to check.

Finished code: read, do not edit. shop, blog and mail answer; backup has an
address where nothing is listening, so it is always down.
"""
import socket


def start_demo(path):
    """Start the services and write their addresses to a services file."""
    lines = ["# Written by watchpost/demo.py each time the demo starts."]
    for name in ["shop", "blog", "mail", "backup"]:
        server = socket.socket()
        server.bind(("127.0.0.1", 0))  # port 0: any free one
        port = server.getsockname()[1]
        if name == "backup":
            server.close()
        else:
            server.listen()
            _running.append(server)
        lines.append(f"{name} = 127.0.0.1:{port}")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


_running = []  # keeps the servers open until the program ends
