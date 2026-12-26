---
title: "Lab: a bridge is a switch"
summary: You build a three-port switch from a Linux bridge, and see how it makes one broadcast domain, as a switch in the simulator does.
order: 3
files: [lab.sh]
run: python run.py
hints:
  - "`ip link add br0 type bridge` creates the switch, and `ip link set br0 up` brings it up. A bridge that is down forwards nothing."
  - "Each host needs its own veth pair: one end goes into the bridge, and the other end keeps the address. Use clear names, such as `h1` and `h1br`."
  - "`ip link set h1br master br0` is like plugging a cable into a switch port. Both the port and the host end must be `up`."
  - "Give the bridge end NO address, because a switch port has no IP. Put 10.0.0.1/24, 10.0.0.2/24 and 10.0.0.3/24 on h1, h2 and h3."
---

## What you'll learn

Switches are the centre of the CCNA access topics. Linux has a switch of its own,
called a bridge. When you build one yourself, you see what each part of a switch
does.

After this lesson you can:

- create a Linux bridge and bring it up;
- plug the ends of veth pairs into the bridge as switch ports;
- show the ports and the MAC address table of the bridge;
- explain the difference between layer 2 and layer 3.

Builds on: lesson 2, *Lab: two hosts, one cable*, and Network Access lesson 1,
*VLANs and access ports*.

This lesson covers one bridge with three hosts in one subnet. It does not cover
routing between subnets (Network Fundamentals lesson 2, *Routing between two
subnets*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **Linux bridge** | a switch in the kernel: it learns MAC addresses, floods unknown ones, and forwards inside one broadcast domain |
| **flood** | to send a frame out of every other port because the destination is unknown |
| **MAC address table** (FDB, forwarding database) | where the bridge records which port each MAC address is on |
| **switch port** | the bridge end of a veth pair, which has no address |
| **host end** | the other end, which holds the address |
| **`master br0`** | plugs an interface into the bridge |
| **layer 2 vs layer 3** | reaching hosts in one broadcast domain with no router, or needing a router |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python run.py` | builds your `lab.sh` network in a private namespace and tests it |

### Linux commands (in `lab.sh`)

| Command | What it does |
|---|---|
| `ip link add br0 type bridge` | creates a bridge |
| `ip link set h1br master br0` | attaches a port to the bridge |
| `bridge link` | shows which ports belong to the bridge |
| `bridge fdb show` | shows the MAC address table, like `show mac address-table` |
| `ip link add h1 type veth peer name h1br`, `ip addr add`, `ip link set ... up` | makes the hosts |

---

A **Linux bridge** is a switch. It is not only "like" a switch. It learns MAC
addresses, and it forwards inside one broadcast domain. When it does not know the
destination, it can **flood** the frame (send it out of every other port). That
is the definition of a switch.

Building one makes the VLAN lessons concrete. Everything attached to one bridge
is one broadcast domain, as everything in one VLAN was.

## The pieces

First create the bridge and bring it up:

```bash
ip link add br0 type bridge
ip link set br0 up
```

Then make a veth pair for each host, and put one end in the bridge:

```bash
ip link add h1 type veth peer name h1br
ip link set h1br master br0      # plug this end into the switch
ip link set h1br up              # the switch port
ip addr add 10.0.0.1/24 dev h1   # the host end keeps the address
ip link set h1 up
```

`master br0` is the cable going into the switch port. The end in the bridge is
the **switch port**, and it gets **no address**. A switch port does not have one,
and it is worth learning this early. The address belongs to the **host end**.

## What you can see

These commands show the state of the bridge:

```bash
bridge link          # which ports belong to the bridge
bridge fdb show      # the MAC address table it has learned
ip -br addr          # everything at once
```

`bridge fdb show` is the real form of `show mac address-table`. Its name comes
from FDB, the forwarding database. A bridge learns where each MAC address is from
the source address of the frames that arrive, as a switch does.

Your script leaves all three host ends in the same namespace. The kernel would
answer a ping between them itself, and nothing would cross `br0`. So **Run** and
**Check** first move `h1`, `h2` and `h3` into namespaces of their own, as you did
by hand in lesson 2. Then every ping crosses the bridge and fills the table.

## The thing worth noticing

Picture three separate hosts on one bridge, all in one subnet. They can all reach
each other, and **none of them has a route through a router**. `ip route` shows
only the connected subnet. They are in one broadcast domain, so ARP finds the
destination directly and the bridge delivers the frame.

That is **layer 2 vs layer 3** in one observation. Put a host in a different
subnet, and this stops working. You then need a router.

## Your turn

In `lab.sh`, build a three-port switch:

- a bridge called `br0`, which is up;
- three veth pairs: `h1` and `h1br`, `h2` and `h2br`, `h3` and `h3br`;
- each end whose name ends in `br` attached to `br0` with `master br0`, and up;
- the address 10.0.0.1/24 on `h1`, 10.0.0.2/24 on `h2` and 10.0.0.3/24 on `h3`,
  with all three up.

Each host must reach the other two through the bridge. Press **Run**, which runs
`python run.py`. It shows the bridge ports, the addresses, the ping results and
the MAC address table. Then press **Check**. You pass when every test passes.

## Key points

- `ip link add br0 type bridge` creates a switch, and it forwards nothing until
  it is up.
- `ip link set h1br master br0` makes one end a switch port, and that end has no
  address.
- `bridge link` shows the ports, and `bridge fdb show` shows the MAC address
  table.
- Hosts in one broadcast domain and subnet need no router. A different subnet
  needs one.

Next: the *Arena* section, with timed challenges on the CCNA topics.
