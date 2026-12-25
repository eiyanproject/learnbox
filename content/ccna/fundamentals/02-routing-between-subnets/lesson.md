---
title: Routing between two subnets
summary: Why two hosts on different subnets cannot talk without a router, what a default gateway is for, and the connected routes that a router adds by itself.
order: 2
files: [r1.ios]
run: python lab.py
hints:
  - "Both sides need to work. Configure GigabitEthernet0/0 for 192.168.1.0/24 and GigabitEthernet0/1 for 192.168.2.0/24. Each needs an address and `no shutdown`."
  - "Each interface address must be the default gateway that the PCs on that side already use: 192.168.1.1 on one side, 192.168.2.1 on the other."
  - "You do not write any `ip route` command here. A router adds a route by itself for every subnet where it has an up interface with an address. These are the `C` lines in `show ip route`."
  - "If one side works and the other does not, run `show ip interface brief` and check both interfaces. The usual cause is a missing `no shutdown` on the second one."
---

## What you'll learn

Two computers on different networks cannot talk directly. A router has to pass
their traffic on. This is the base of all routing, and the exam asks you to
follow a packet across it.

After this lesson you can:

- decide whether a host sends to the destination directly or to its default
  gateway;
- configure two router interfaces so that two subnets can talk;
- read connected routes in `show ip route`;
- find which side of the router a failed ping is broken on.

Builds on: lesson 1, *Interfaces and addresses*.

This lesson covers two subnets that are both connected to one router. It does not
cover how to calculate subnets (lesson 3, *Subnetting without a calculator*). It
does not cover routes to distant subnets (lesson 4, *Static routes, and the
return path*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **host** | a device at the end of a network, such as a PC or a server |
| **subnet** | a range of addresses that a host can reach directly, without a router |
| **`/24`** | the short form of the subnet mask `255.255.255.0` |
| **default gateway** | the router where a host sends everything that is outside its subnet |
| **IP address** | the layer 3 address of the final destination |
| **MAC address** | the hardware (layer 2) address that a frame is sent to |
| **frame** / **packet** | a unit of layer 2 traffic / a unit of IP traffic, carried inside a frame |
| **layer 2** / **layer 3** | frames between devices on one network / packets from end to end |
| **next hop** | the next device on the path |
| **routing table** | the list of routes that a router knows |
| **connected route** | `C`: a route to a subnet where the router has an up interface. It appears by itself |
| **static route** | a route that you type in yourself (lesson 4) |
| **near interface** / **far interface** | the router interface on your side / on the other side |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `interface`, `ip address`, `no shutdown` | select an interface, give it an address, switch it on |
| `show ip route` | the routing table; `C` means connected, `S` means static |
| `ping ADDRESS` | tests whether an address answers |

---

A **subnet** is a range of addresses that can reach each other without a router.
A **host** is a device at the end of a network, such as a PC.

PC1 is on the subnet `192.168.1.0/24`, and PC2 is on `192.168.2.0/24`. The `/24`
is the short form of the mask `255.255.255.0`. The two PCs are three metres apart,
but they cannot talk. A host can only deliver a frame directly to a device inside
its own subnet. A **frame** is one unit of traffic on the local network. The host
hands everything else to its **default gateway**, a router, and hopes.

## How a host decides

Before a host sends anything, it must know whether the destination is near or far.
It works this out from its own address and mask:

```
my address    192.168.1.10
my mask       255.255.255.0   ->  my subnet is 192.168.1.0 - 192.168.1.255
destination   192.168.2.10    ->  outside my subnet
```

The host then does one of two things:

- **Inside its subnet:** it sends the frame straight to the destination.
- **Outside its subnet:** it sends the frame to the gateway's **MAC address**, but
  the packet inside still carries the destination's **IP address**.

A **MAC address** is the hardware address of a network connection. It belongs to
**layer 2**, the level of frames inside one network. An **IP address** belongs to
**layer 3**, the level of packets between networks.

So the layer 2 address names the **next hop**, the next device on the path. The
layer 3 address names the final target. This split is the most important idea in
routing, and it repeats at every hop.

If a host has no gateway and the destination is outside its subnet, sending fails.
There is nowhere to send the traffic.

## Connected routes: what the router adds by itself

A router keeps a **routing table**, a list of the subnets it knows and how to
reach them. When you give an interface an address and it is up, the router adds a
route to that subnet by itself. The command `show ip route` shows the table:

```
R1# show ip route
Codes: C - connected, S - static
C        192.168.1.0/24 is directly connected, GigabitEthernet0/0
C        192.168.2.0/24 is directly connected, GigabitEthernet0/1
```

`C` means **connected**. The router is saying that it has an interface in this
subnet, so it can deliver there directly. You do not configure these routes, and
you cannot delete them. They appear
when the interface has an address and is up, and vanish when it goes down.

This topology needs only the two connected routes. A router that joins two subnets
connected to itself needs no `ip route` command. A **static route** is a route you
type in with `ip route` (lesson 4). The exam likes to offer you a static route
that you do not need.

## Finding where a ping fails

When a ping fails, always ask *which part of the path* is broken. Use these checks
in order:

1. From the PC, ping the router's near interface, the one on the PC's side. If
   this fails, the problem is local: the address, the mask, or an interface that
   is down.
2. Ping the router's far interface, the one on the other side. If this works but
   the far PC does not answer, the problem is on the far side.
3. Run `show ip route` on the router. If the destination subnet is not listed,
   the router does not know where to send the traffic, whatever the PCs do.

## Your turn

The topology is `one-router` again. In `r1.ios`, configure **both** interfaces so
that PC1 and PC2 can reach each other:

| Interface | Address | Mask |
|---|---|---|
| GigabitEthernet0/0 | 192.168.1.1 | 255.255.255.0 |
| GigabitEthernet0/1 | 192.168.2.1 | 255.255.255.0 |

Both interfaces must be up. You do not need any static route, and the tests
reject one.

Press **Run** to apply your file and run the pings between PC1, PC2 and R1. Each
line says `reachable` with the path, or `UNREACHABLE` with the reason. Then press
**Check**. You pass when every test passes.

## Key points

- A host sends directly inside its subnet, and to its default gateway outside it.
- Each router interface needs an address and `no shutdown`, and it serves as the
  gateway of its subnet.
- A `C` route appears by itself for each up interface with an address.
- Ping the near interface, then the far one, then read the routing table.

Next: lesson 3, *Subnetting without a calculator*, shows how to work out where a
subnet starts and ends.
