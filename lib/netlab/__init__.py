"""netlab - a small Cisco-shaped network simulator for the learnbox CCNA track.

Typical use in a lesson test:

    from netlab import Lab, apply_config, topology

    lab = topology("two-routers")
    errors = apply_config(lab, "R1", open("r1.ios").read())
    assert errors == []
    assert lab.ping("PC1", "PC2")

and interactively, from the terminal:

    netlab console two-routers R1
"""

from . import ns
from .ios import Console, apply_config
from .lab import Lab, PingResult, TraceHop
from .lesson import build, report
from .model import ConfigError, Device, Host, Interface, Router, Switch
from .topologies import names as topology_names
from .topologies import topology

__all__ = [
    "ConfigError",
    "Console",
    "Device",
    "Host",
    "Interface",
    "Lab",
    "PingResult",
    "Router",
    "Switch",
    "TraceHop",
    "apply_config",
    "build",
    "ns",
    "report",
    "topology",
    "topology_names",
]
