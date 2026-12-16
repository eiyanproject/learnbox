# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.

import argparse
import sys


# Drill 1: Return an `ArgumentParser` with a positional `name` and an option `--times`, an `int` that is 1 when left out. Example: `make_parser().parse_args(["Ana", "--times", "3"]).times` is `3`.
# Uses: `add_argument`, `type=int`, `default`
def make_parser():
    parser = argparse.ArgumentParser(prog="greet")
    parser.add_argument("name")
    parser.add_argument("--times", type=int, default=1)
    return parser


# Drill 2: Write a testable `main` that takes a list of arguments: it prints `Hello, <name>` for one argument and returns 0, or prints `usage: greet NAME` to stderr and returns 2. Example: `greet_main(["Ana"])` prints `Hello, Ana`.
# Uses: `argv` as a parameter, `sys.stderr`, exit codes
def greet_main(argv):
    if len(argv) != 1:
        print("usage: greet NAME", file=sys.stderr)
        return 2  # 2 is the usual code for a usage error
    print(f"Hello, {argv[0]}")
    return 0
