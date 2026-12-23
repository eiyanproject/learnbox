"""Pretend services on this machine. Finished code: read, do not edit.

shop and blog answer. mail hangs up on its first two callers, so only a
patient check finds it up. Nothing listens at backup's address.
"""
import socket
import threading


def start_demo():
    """Start the services. Returns a list of (name, port) pairs."""
    services = []
    for name, rude in [("shop", 0), ("blog", 0), ("mail", 2), ("backup", None)]:
        server = socket.create_server(("127.0.0.1", 0))  # port 0: any free one
        services.append((name, server.getsockname()[1]))
        if rude is None:
            server.close()
        else:
            # A daemon thread ends with the program.
            threading.Thread(target=_serve, args=(server, rude), daemon=True).start()
    return services


def _serve(server, rude):
    while True:
        conn, _ = server.accept()
        with conn:
            if rude > 0:
                rude -= 1
            else:
                conn.sendall(b"hello\n")
