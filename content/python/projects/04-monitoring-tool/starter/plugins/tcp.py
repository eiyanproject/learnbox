"""tcp://host:port is up when something accepts a connection."""
import asyncio

from watchpost.registry import registry


@registry.register("tcp")
class TcpCheck:
    def __init__(self, service):
        self.name, self.service = service.name, service

    async def run(self) -> str:
        _, writer = await asyncio.open_connection(self.service.host, self.service.port)
        writer.close()
        return "connected"
