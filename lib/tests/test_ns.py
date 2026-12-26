"""The real-kernel lab helper: a ping between two isolated ends must cross the cable."""

import pytest

from netlab import ns

pytestmark = pytest.mark.skipif(
    not ns.capabilities()["ping"], reason="network namespaces or ping unavailable here"
)

CABLE = """
ip link add veth0 type veth peer name veth1
ip addr add 10.1.1.1/24 dev veth0
ip addr add 10.1.1.2/24 dev veth1
ip link set veth0 up
"""
PING = "\nisolate veth1 && ping -c1 -i0.2 -w2 10.1.1.2 >/dev/null 2>&1 && echo CROSSED || echo NO\n"


def test_isolate_keeps_the_address_and_state_of_the_far_end():
    out = ns.run(CABLE + "ip link set veth1 up\n" + ns.ISOLATE + PING)
    assert out.stdout.split() == ["CROSSED"], out.stderr


def test_a_far_end_that_was_down_stays_down():
    out = ns.run(CABLE + ns.ISOLATE + PING)
    assert out.stdout.split() == ["NO"], "the kernel must not answer this ping itself"


def test_isolate_reports_a_missing_interface():
    out = ns.run(ns.ISOLATE + PING)
    assert out.stdout.split() == ["NO"]
