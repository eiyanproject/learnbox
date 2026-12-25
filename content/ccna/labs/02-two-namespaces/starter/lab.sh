#!/bin/bash
# Two network namespaces joined by a veth pair (a virtual cable).
#
# 1. create the pair
# 2. start a second namespace, kept alive by a background process
# 3. move veth1 into it
# 4. give both ends an address and bring them up
#
# Save the pid of the second namespace's process in a variable called `peer`.
# The test uses it.

