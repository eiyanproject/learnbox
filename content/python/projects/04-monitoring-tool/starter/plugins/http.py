"""http://host:port/path is up when it answers with status 200."""
import asyncio

from watchpost.registry import registry


@registry.register("http")
class HttpCheck:
    def __init__(self, service):
        self.name, self.service = service.name, service

    async def run(self) -> str:
        s = self.service
        reader, writer = await asyncio.open_connection(s.host, s.port or 80)
        try:
            writer.write(f"GET {s.path} HTTP/1.1\r\nHost: {s.host}\r\nConnection: close\r\n\r\n".encode())
            await writer.drain()
            parts = (await reader.readline()).split()
        finally:
            writer.close()
        if len(parts) < 2 or not parts[0].startswith(b"HTTP/"):
            raise ValueError("not an HTTP answer")
        if parts[1] != b"200":
            raise ValueError(f"HTTP {parts[1].decode()}")
        return "HTTP 200"
