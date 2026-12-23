"""The status page: a very small web server."""
import asyncio
import json
import logging

from watchpost.state import LatestResults

log = logging.getLogger("watchpost.server")
READ_TIMEOUT = 2.0  # seconds a browser gets to send its request


def response(status: str, body: str, kind: str = "text/plain") -> bytes:
    """A complete HTTP response: response("200 OK", "hello")."""
    data = body.encode()
    head = f"HTTP/1.1 {status}\r\nContent-Type: {kind}\r\nContent-Length: {len(data)}\r\nConnection: close\r\n\r\n"
    return head.encode() + data


class StatusPage:
    def __init__(self, latest: LatestResults):
        self.latest = latest

    def answer(self, path: str) -> bytes:
        """The response for a path."""
        if path == "/healthz":
            return response("200 OK", "ok\n")
        if path == "/status":
            rows = [{"service": r.service, "status": r.status.value, "detail": r.detail, "ms": r.ms}
                    for r in self.latest.snapshot()]
            return response("200 OK", json.dumps(rows) + "\n", "application/json")
        return response("404 Not Found", "try /status\n")

    async def handle(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        """Answer one request. asyncio calls this for every connection.

        1. Read one line, such as b"GET /status HTTP/1.1\\r\\n". It has three
           parts with spaces between them: the method, the path, the version.
        2. Read the lines after it, up to and including the first blank one.
        3. Write the response and drain the writer:
             not three parts      response("400 Bad Request", "bad request\\n")
             method not GET       response("405 Method Not Allowed", "only GET\\n")
             otherwise            self.answer(path)

        Steps 1 and 2 together get READ_TIMEOUT seconds. After that, or when
        the connection breaks (OSError), send nothing. Close the writer
        whatever happens, and let neither of those two errors out.

        Practises: Pro 5, An async network server.
        """
        raise NotImplementedError("StatusPage.handle() in watchpost/server.py")


async def serve_until(stop: asyncio.Event, handler, port: int, background) -> None:
    """Serve on 127.0.0.1, and run background(), until `stop` is set.

    1. Start a server that calls handler for each connection, on `port`.
    2. Call announce(server).
    3. Run the coroutine background() as a task, and wait until `stop` is set
       or that task ends, whichever comes first.
    4. Clean up in every case: cancel the task if it is still running and
       wait for it to finish, and close the server.

    When background() raised an exception, raise it here after the clean-up:
    a monitor that has stopped checking must not keep serving old results.

    Practises: Pro 5, An async network server, and Advanced 8, asyncio
    (tasks and cancelling).
    """
    raise NotImplementedError("serve_until() in watchpost/server.py")


def announce(server: asyncio.Server) -> None:
    port = server.sockets[0].getsockname()[1]
    print(f"status page: http://127.0.0.1:{port}/status   (Ctrl+C stops)", flush=True)
