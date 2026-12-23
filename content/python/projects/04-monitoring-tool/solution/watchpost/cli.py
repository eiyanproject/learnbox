"""The command line: options, and what each command does."""
import argparse
import asyncio
import logging
import signal
import sys
from pathlib import Path

from watchpost import demo, logs, server
from watchpost.models import Status
from watchpost.plugins import load_plugins
from watchpost.registry import registry
from watchpost.runner import check_all
from watchpost.services import read_services
from watchpost.state import LatestResults

HERE = Path(__file__).parent.parent
log = logging.getLogger("watchpost.cli")


def build_parser() -> argparse.ArgumentParser:
    """Describe the command line.

    Options that go before the command:
      --services FILE   default "data/services.txt"
      --demo            a flag: use the demo services instead of a file
      --verbose, -v     a flag

    Exactly one command has to follow. Its name ends up in args.command:
      check             with --timeout SECONDS, a float, default 1.0
      watch             with --timeout as well, --rounds N, an int, default 3,
                        and --every SECONDS, a float, default 1.0
      serve             with --timeout and --every as well, and --port N, an
                        int, default 0

    argparse itself prints an error and exits with status 2 when the command
    is missing or a value has the wrong type.

    Practises: Pro 2, Command-line tools.
    """
    parser = argparse.ArgumentParser(prog="watchpost", description="A small service monitor.")
    parser.add_argument("--services", metavar="FILE", default="data/services.txt")
    parser.add_argument("--demo", action="store_true", help="check demo services")
    parser.add_argument("--verbose", "-v", action="store_true")
    # Without required=True, a missing command would only leave None here.
    commands = parser.add_subparsers(dest="command", required=True)

    check = commands.add_parser("check", help="check everything once")
    watch = commands.add_parser("watch", help="keep checking")
    serve = commands.add_parser("serve", help="keep checking, with a status page")
    for command in (check, watch, serve):
        command.add_argument("--timeout", type=float, default=1.0)
    for command in (watch, serve):
        command.add_argument("--every", type=float, default=1.0)
    watch.add_argument("--rounds", type=int, default=3)
    serve.add_argument("--port", type=int, default=0)
    return parser


def load_checks(services, plugins_folder=HERE / "plugins"):
    """Load the plugins, then make a check for every service."""
    _, errors = load_plugins(plugins_folder)
    for name, error in errors.items():
        if error.startswith("NotImplementedError: "):  # a gap, not a bad plugin
            raise NotImplementedError(error.removeprefix("NotImplementedError: "))
        log.warning("plugin %s not loaded: %s", name, error)
    return [registry.create(service) for service in services]


async def one_round(checks, latest, timeout):
    for result in await check_all(checks, timeout=timeout, limit=10):
        latest.record(result)


async def watch(checks, latest, args):
    """The watch and serve commands' loop. rounds is None for serve."""
    done = 0
    rounds = getattr(args, "rounds", None)
    while rounds is None or done < rounds:
        if done:
            await asyncio.sleep(args.every)
        await one_round(checks, latest, args.timeout)
        done += 1


async def run(args) -> int:
    path = await demo.start_demo() if args.demo else args.services
    checks = load_checks(read_services(path))
    latest = LatestResults()

    if args.command == "check":
        await one_round(checks, latest, args.timeout)
    elif args.command == "watch":
        await watch(checks, latest, args)
    else:
        stop = asyncio.Event()
        loop = asyncio.get_running_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):  # Ctrl+C, and kill
            loop.add_signal_handler(sig, stop.set)
        site = server.StatusPage(latest)
        await server.serve_until(stop, site.handle, args.port, lambda: watch(checks, latest, args))

    for r in latest.snapshot():
        print(f"{r.service:<10}{r.status.value:<6}{r.ms:>5}ms  {r.detail}")
    return 1 if any(r.status is Status.DOWN for r in latest.snapshot()) else 0


def main(argv) -> int:
    try:
        args = build_parser().parse_args(argv)
        logs.setup_logging(sys.stderr, verbose=args.verbose)
        return asyncio.run(run(args))
    except NotImplementedError as gap:
        print(f"Still to write: {gap}")
    except (OSError, ValueError, LookupError) as e:  # a missing file, a bad line, a taken port
        print(f"watchpost: {e}", file=sys.stderr)
    except KeyboardInterrupt:
        print("stopped")
    return 2
