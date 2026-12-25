#!/bin/bash
# Build a three-port switch from a Linux bridge (a switch inside the kernel).
#
#   h1 ---- [ br0 ] ---- h2
#              |
#              h3
#
# The ends whose names end in br plug into the bridge and have no address.
# h1, h2 and h3 hold 10.0.0.1/24, 10.0.0.2/24 and 10.0.0.3/24.

