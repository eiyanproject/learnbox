# Practice drills. You write each one in the lesson text, in the box under
# the part that teaches it; this file is where they are saved. Keep the
# `# Drill N:` lines: they mark where each drill starts.


# Drill 1: Turn one line of bytes from a client into `(command, args)`: the first word in upper case, then a list of the rest, at most two more. Return `None` for a blank line. Example: `parse_command(b"set k hello world\n")` returns `("SET", ["k", "hello world"])`.
# Uses: `decode`, `strip`, `split(maxsplit=...)`
def parse_command(line):
    parts = line.decode().strip().split(maxsplit=2)
    if not parts:
        return None
    # maxsplit keeps spaces inside the value.
    return parts[0].upper(), parts[1:]


# Drill 2: Return the bytes a server sends back: `OK <text>` or `ERR <text>` by `ok`, ending in a newline. Example: `reply(False, "no key")` returns `b"ERR no key\n"`.
# Uses: `encode`, a line ending
def reply(ok, text):
    status = "OK" if ok else "ERR"
    return f"{status} {text}\n".encode()
