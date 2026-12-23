"""Pretend services on this machine. Finished code: read, do not edit."""
import asyncio
from pathlib import Path

LIST = Path("data/demo_services.txt")
_servers = []  # keeps the servers open until the program ends


async def start_demo(path=LIST) -> Path:
    """Start the services and write the list of them to `path`."""
    lines = ["# Written by watchpost/demo.py each time the demo starts.", "disk = disk://localhost/"]
    for name, status in [("shop", 200), ("blog", 200), ("api", 503)]:
        lines.append(f"{name} = http://127.0.0.1:{await _serve(_web_handler(status))}/health")
    lines.append(f"mail = tcp://127.0.0.1:{await _serve(_hang_up)}")
    path.write_text("\n".join(lines) + "\n")
    return path


async def _serve(handler) -> int:
    server = await asyncio.start_server(handler, "127.0.0.1", 0)  # any free port
    _servers.append(server)
    return server.sockets[0].getsockname()[1]


def _web_handler(status):
    async def handle(reader, writer):
        try:
            await reader.readuntil(b"\r\n\r\n")
            writer.write(f"HTTP/1.1 {status} Demo\r\nContent-Length: 0\r\n\r\n".encode())
            await writer.drain()
        except (OSError, asyncio.IncompleteReadError):
            pass  # the caller gave up
        finally:
            writer.close()

    return handle


async def _hang_up(reader, writer):
    writer.close()
