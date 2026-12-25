import pathlib

import pytest

from netlab import ns

pytestmark = pytest.mark.skipif(
    not ns.available() or not ns.capabilities()["bridge"],
    reason="unprivileged network namespaces with bridges are unavailable here",
)

SCRIPT = pathlib.Path("lab.sh").read_text(encoding="utf-8")


def run(extra=""):
    return ns.run(SCRIPT + "\n" + extra)


def test_the_script_runs_without_errors():
    result = run()
    assert result.ok, f"lab.sh should run without errors. Fix the command that this message names:\n{result.stderr}"


def test_the_bridge_exists_and_is_up():
    result = run("ip -j link show br0")
    assert result.ok, f"expected a bridge called br0. Create it with ip link add br0 type bridge:\n{result.stderr}"
    assert "UP" in result.json()[0]["flags"], "br0 is down, and a bridge that is down forwards nothing. Run: ip link set br0 up"


def test_all_three_hosts_are_addressed():
    for n in (1, 2, 3):
        found = ns.addrs(SCRIPT, f"h{n}")
        assert f"10.0.0.{n}/24" in found, f"h{n} should have 10.0.0.{n}/24, has {found}. Use ip addr add with dev h{n}"


def test_all_three_ports_are_in_the_bridge():
    result = run("bridge link")
    for n in (1, 2, 3):
        assert f"h{n}br" in result.stdout, f"h{n}br should be a port of br0. Run: ip link set h{n}br master br0"


def test_the_switch_ports_have_no_addresses():
    """A switch port does not have an IP; the host end does."""
    for n in (1, 2, 3):
        assert ns.addrs(SCRIPT, f"h{n}br") == [], (
            f"h{n}br should have no address, because it is a switch port. Put the address on h{n}"
        )


@pytest.mark.skipif(not ns.capabilities()["ping"], reason="ICMP is not permitted here")
def test_every_host_reaches_every_other():
    result = run(
        'for a in 1 2 3; do ping -c1 -W2 10.0.0.$a >/dev/null 2>&1 '
        '&& echo "OK$a" || echo "FAIL$a"; done'
    )
    for n in (1, 2, 3):
        assert f"OK{n}" in result.stdout, f"expected 10.0.0.{n} to answer a ping. Check that h{n} has this address and is up"


@pytest.mark.skipif(not ns.capabilities()["ping"], reason="ICMP is not permitted here")
def test_no_routing_is_involved():
    """One broadcast domain: the only route is the connected subnet."""
    result = run("ping -c1 -W2 10.0.0.2 >/dev/null 2>&1; ip route")
    assert "default" not in result.stdout, (
        "there should be no default route, because these hosts share one subnet. Remove any ip route add default line"
    )
