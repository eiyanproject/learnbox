#!/bin/bash
# Build the lab with ip commands. It runs inside your own network namespace
# (a private copy of the networking stack), where you are root.
# Nothing here can affect the rest of the machine.
#
# Create a veth pair (a virtual cable), give both ends an address in
# 10.1.1.0/24, and bring them up.

