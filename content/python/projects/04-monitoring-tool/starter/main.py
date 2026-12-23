"""Watchpost, stage 4: the finished tool.

    python main.py check                 check everything once
    python main.py watch --rounds 5      keep checking
    python main.py serve                 keep checking, with a status page
    python main.py --help                every option
"""
import sys

from watchpost.cli import main

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
