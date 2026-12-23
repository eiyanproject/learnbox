"""Pretend services on this machine. Finished code: read, do not edit.

Most answer at once. "api" fails every second request, "search" takes far too
long, and nothing listens at the address of "backup".
"""
import asyncio

from watchpost.checks import Check, HttpCheck, TcpCheck

_servers = []  # keeps the servers open until the program ends


async def start_demo() -> list[Check]:
    """Start the services and return a check for each."""
    checks: list[Check] = []
    for name, status, delay in [
        ("shop", [200], 0.05), ("blog", [200], 0.1), ("wiki", [200], 0.15),
        ("photos", [200], 0.2), ("api", [200, 503], 0.05), ("search", [200], 30),
    ]:
        port = await _serve(_web_handler(status, delay))
        checks.append(HttpCheck(name, "127.0.0.1", port, "/health"))
    checks.append(TcpCheck("mail", "127.0.0.1", await _serve(_hang_up)))

    unused = await asyncio.start_server(_hang_up, "127.0.0.1", 0)
    checks.append(TcpCheck("backup", "127.0.0.1", unused.sockets[0].getsockname()[1]))
    unused.close()
    return checks


async def _serve(handler) -> int:
    server = await asyncio.start_server(handler, "127.0.0.1", 0)  # any free port
    _servers.append(server)
    return server.sockets[0].getsockname()[1]


def _web_handler(statuses, delay):
    requests = 0

    async def handle(reader, writer):
        nonlocal requests
        status = statuses[requests % len(statuses)]
        requests += 1
        try:
            await reader.readuntil(b"\r\n\r\n")
            await asyncio.sleep(delay)
            writer.write(f"HTTP/1.1 {status} Demo\r\nContent-Length: 0\r\n\r\n".encode())
            await writer.drain()
        except (OSError, asyncio.IncompleteReadError, asyncio.CancelledError):
            pass  # the caller gave up, or the program is ending
        finally:
            writer.close()

    return handle


async def _hang_up(reader, writer):
    writer.close()
