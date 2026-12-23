"""disk://localhost/some/folder is up while that disk has room left."""
import shutil

from watchpost.registry import registry


@registry.register("disk")
class DiskCheck:
    def __init__(self, service):
        self.name, self.folder = service.name, service.path

    async def run(self) -> str:
        usage = shutil.disk_usage(self.folder)
        free = usage.free / usage.total * 100
        if free < 1:
            raise ValueError(f"only {free:.1f}% free")
        return f"{free:.0f}% free"
