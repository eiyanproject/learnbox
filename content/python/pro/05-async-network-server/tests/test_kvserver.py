import asyncio

from kvserver import KVServer


async def with_server(scenario):
    kv = KVServer()
    port = await asyncio.wait_for(kv.start(), 5)
    assert isinstance(port, int) and port > 0, (
        f"start() returned {port!r}; return the listening port, self.server.sockets[0].getsockname()[1]"
    )
    try:
        return await asyncio.wait_for(scenario(port), 10)
    finally:
        await asyncio.wait_for(kv.stop(), 5)


async def client(port):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)

    async def ask(line):
        writer.write((line + "\n").encode())
        await writer.drain()
        return (await reader.readline()).decode().rstrip("\n")

    async def expect(line, want):
        got = await ask(line)
        assert got == want, f"sent {line!r}, the server replied {got!r}, expected {want!r}"

    return reader, writer, ask, expect


def test_set_get_del_keys():
    async def scenario(port):
        _, writer, _, expect = await client(port)
        for line, want in [
            ("GET missing", "NIL"),
            ("SET name Ana Wijaya", "OK"),
            ("GET name", "Ana Wijaya"),
            ("SET city Jakarta", "OK"),
            ("KEYS", "city name"),
            ("DEL name", "1"),
            ("DEL name", "0"),
            ("KEYS", "city"),
        ]:
            await expect(line, want)
        writer.close()

    asyncio.run(with_server(scenario))


def test_errors_keep_connection_open():
    async def scenario(port):
        _, writer, _, expect = await client(port)
        await expect("FLY away", "ERR unknown command")
        await expect("GET", "ERR unknown command")
        await expect("SET k v", "OK")
        writer.close()

    asyncio.run(with_server(scenario))


def test_quit_closes_connection():
    async def scenario(port):
        reader, writer, _, expect = await client(port)
        await expect("QUIT", "BYE")
        rest = await reader.read()
        assert rest == b"", f"after BYE the server sent {rest!r}; break out of the loop so the connection closes"
        writer.close()

    asyncio.run(with_server(scenario))


def test_clients_share_the_store_and_run_concurrently():
    async def scenario(port):
        _, w1, ask1, expect1 = await client(port)
        _, w2, _, expect2 = await client(port)
        await expect1("SET shared 42", "OK")
        await expect2("GET shared", "42")

        async def many(i):
            _, w, _, expect = await client(port)
            for j in range(20):
                await expect(f"SET k{i}-{j} {j}", "OK")
            w.close()

        await asyncio.gather(*(many(i) for i in range(10)))
        keys = (await ask1("KEYS")).split()
        assert len(keys) == 201, f"after 10 clients set 20 keys each, KEYS listed {len(keys)} keys, expected 201"
        w1.close()
        w2.close()

    asyncio.run(with_server(scenario))
