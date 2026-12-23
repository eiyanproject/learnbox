"""The kinds of check. Each one fits the Check protocol."""
import asyncio
from typing import Protocol


class Check(Protocol):
    name: str

    async def run(self) -> str:
        """Check once. Return what was found; raise OSError or ValueError."""
        ...


class TcpCheck:
    """Up when something accepts a connection. Finished code: a model."""

    def __init__(self, name: str, host: str, port: int):
        self.name, self.host, self.port = name, host, port

    async def run(self) -> str:
        reader, writer = await asyncio.open_connection(self.host, self.port)
        writer.close()
        await writer.wait_closed()
        return "connected"


class HttpCheck:
    """Up when a web server answers with status 200."""

    def __init__(self, name: str, host: str, port: int, path: str = "/"):
        self.name, self.host, self.port, self.path = name, host, port, path

    async def run(self) -> str:
        """Ask for self.path and look at the first line of the answer.

        1. Open a connection to self.host and self.port.
        2. Send build_request(self.host, self.path), and drain the writer.
        3. Read one line and give it to parse_status, which returns a number.
        4. Return "HTTP 200" for 200. For any other number raise ValueError
           with the text "HTTP 503" (with that number).

        Close the writer whatever happens, also when a step raises. Set no
        time limit here: run_check does that.

        Practises: Advanced 8, asyncio, and Advanced 4, Type hints and
        protocols.
        """
        reader, writer = await asyncio.open_connection(self.host, self.port)
        try:
            writer.write(build_request(self.host, self.path))
            await writer.drain()
            status = parse_status(await reader.readline())
        finally:
            # No await here: when a timeout cancels us, leave at once.
            writer.close()
        if status != 200:
            raise ValueError(f"HTTP {status}")
        return "HTTP 200"


def build_request(host: str, path: str) -> bytes:
    """A complete HTTP request, ready to send."""
    return f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n".encode()


def parse_status(line: bytes) -> int:
    """b"HTTP/1.1 200 OK" gives 200. Raises ValueError for anything else."""
    parts = line.split()
    if len(parts) < 2 or not parts[0].startswith(b"HTTP/") or not parts[1].isdigit():
        raise ValueError("not an HTTP answer")
    return int(parts[1])
