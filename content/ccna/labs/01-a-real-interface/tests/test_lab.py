import pathlib

import pytest

from netlab import ns

pytestmark = pytest.mark.skipif(
    not ns.available(),
    reason="unprivileged network namespaces are unavailable here (the container needs nesting)",
)

SCRIPT = pathlib.Path("lab.sh").read_text(encoding="utf-8")


def run(extra=""):
    return ns.run(SCRIPT + "\n" + extra)


def test_the_script_runs_without_errors():
    result = run()
    assert result.ok, f"lab.sh should run without errors. Fix the command that this message names:\n{result.stderr}"


def test_the_veth_pair_exists():
    result = run("ip -j link show veth0")
    assert result.ok, f"expected an interface called veth0. Create the pair with ip link add:\n{result.stderr}"
    result = run("ip -j link show veth1")
    assert result.ok, "expected an interface called veth1. Create both ends with one command: ip link add veth0 type veth peer name veth1"


def test_veth0_has_the_right_address():
    assert "10.1.1.1/24" in ns.addrs(SCRIPT, "veth0"), "veth0 should have 10.1.1.1/24: use ip addr add with dev veth0"


def test_veth1_has_the_right_address():
    assert "10.1.1.2/24" in ns.addrs(SCRIPT, "veth1"), "veth1 should have 10.1.1.2/24: use ip addr add with dev veth1"


def test_both_ends_are_up():
    result = run("ip -j link show veth0")
    assert "UP" in result.json()[0]["flags"], "veth0 is still down - 'ip link set veth0 up'"
    result = run("ip -j link show veth1")
    assert "UP" in result.json()[0]["flags"], "veth1 is still down. Each end needs its own command: ip link set veth1 up"


@pytest.mark.skipif(not ns.capabilities()["ping"], reason="ICMP is not permitted here")
def test_the_two_ends_can_actually_ping():
    """Real ICMP: veth1 moves to its own namespace, so the ping must cross the cable."""
    result = run(ns.ISOLATE + 'isolate veth1 && ping -c1 -i0.2 -w2 10.1.1.2 >/dev/null 2>&1 && echo ANSWERED || echo SILENT')
    assert "ANSWERED" in result.stdout, (
        "expected 10.1.1.2 to answer the ping. Check both addresses and that both ends are up"
    )
