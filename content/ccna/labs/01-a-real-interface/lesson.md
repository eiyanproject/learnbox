---
title: "Lab: a real interface"
summary: The ideas of the first CCNA lesson on a real Linux kernel instead of a simulator. You meet veth pairs and addresses, and learn why loopback starts down.
order: 1
files: [lab.sh]
run: python run.py
hints:
  - "`ip link add veth0 type veth peer name veth1` creates BOTH ends at once. A veth is always a pair. It is a virtual cable, and a cable has two ends."
  - "`ip addr add 10.1.1.1/24 dev veth0` writes the mask as a prefix length, `/24`, not as a dotted mask. This is Linux, not IOS."
  - "Bring up each end separately: `ip link set veth0 up` and `ip link set veth1 up`. It is the same idea as `no shutdown` in different words."
  - "Give veth0 the address 10.1.1.1/24 and veth1 the address 10.1.1.2/24. Both ends are then in the same subnet."
---

## What you'll learn

Until now, a simulator has played the network. Many real devices and servers run
Linux, so it helps to see the same ideas there. Linux has its own commands for
interfaces and addresses, and the CCNA ideas carry over.

After this lesson you can:

- create a veth pair, which is a virtual cable with two ends;
- give a Linux interface an address and bring it up;
- match the common IOS commands with the Linux `ip` commands;
- explain why loopback is down in a new network namespace.

Builds on: Network Fundamentals lesson 1, *Interfaces and addresses*.

This lesson covers interfaces and addresses on Linux. It does not cover a second
namespace (lesson 2, *Lab: two hosts, one cable*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **kernel** | the core of the operating system |
| **networking stack** | the kernel code that handles interfaces, ARP and routing |
| **ARP** | finds the hardware address for an IP address |
| **ICMP** | the protocol that `ping` uses |
| **network namespace** | a private copy of the networking stack |
| **veth pair** | a virtual cable: two interfaces, and what goes into one comes out of the other |
| **prefix length** | the number after the slash: Linux writes `/24`, not a dotted mask |
| **additive** | `ip addr add` adds another address, but the IOS `ip address` command replaces the old one |
| **`lo`** | the loopback interface, which is down in a new namespace |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python run.py` | builds your `lab.sh` network in a private namespace and tests it |
| `unshare -Urn bash` | opens a shell in your own private network namespace, with no special rights needed |

### Linux commands (in `lab.sh`)

| Command | What it does |
|---|---|
| `ip link add veth0 type veth peer name veth1` | creates a veth pair |
| `ip addr add 10.1.1.1/24 dev veth0` | gives an interface an address |
| `ip link set veth0 up` / `down` | brings the interface up or down |
| `ip -br addr` | shows every interface and address, briefly |
| `ip route` | shows the routing table |
| `ping -c1 10.1.1.2` | sends one ping |
| `ip link set lo up` | brings up loopback |

---

Everything so far has been a simulator. This lab runs on the real Linux
**networking stack**. That is the code in the **kernel** (the core of the
operating system) that handles interfaces, ARP and routing. You use real
interfaces. The kernel also has real **ARP** (it finds the hardware address for
an IP address) and real **ICMP** (the protocol that `ping` uses). If you make a
mistake, the kernel itself tells you, not a model of it.

It is safe because it happens inside a **network namespace**. That is a private
copy of the whole networking stack, with its own interfaces and routing table.
The command `unshare -Urn` creates it. It needs no special rights, and it
disappears when the program in it ends. Nothing that you do here can affect the
machine.

## veth pairs

A **veth pair** is a virtual cable. It always has two interfaces, because a cable
with one end is not a cable:

```bash
ip link add veth0 type veth peer name veth1
```

That one command creates two interfaces. What goes into one end comes out of the
other. Later labs are built from veth pairs. You can use one to connect two
namespaces, to attach something to a bridge (a virtual switch), or to have two
interfaces to try things on.

## The vocabulary, side by side

The table matches each IOS command with its Linux form:

| Cisco IOS | Linux |
|---|---|
| `show ip interface brief` | `ip -br addr` |
| `interface g0/0` + `ip address 10.1.1.1 255.255.255.0` | `ip addr add 10.1.1.1/24 dev veth0` |
| `no shutdown` | `ip link set veth0 up` |
| `shutdown` | `ip link set veth0 down` |
| `show ip route` | `ip route` |
| `ping 10.1.1.2` | `ping -c1 10.1.1.2` |

Notice two differences. First, Linux takes a **prefix length**, such as `/24`,
not a dotted mask. Second, one interface can hold several addresses at once.
`ip addr add` is **additive**: it adds an address and keeps the old ones. The IOS
`ip address` command replaces the old address.

## Loopback starts down

A new namespace has one interface, `lo` (the loopback interface), and it is
**down**. This surprises people the first time. `ping 127.0.0.1` fails inside a
new namespace until you run `ip link set lo up`. Many programs expect loopback to
work, and they fail in confusing ways when it does not.

The lab program brings `lo` up for you before your script runs, so you can work
on the rest. In a shell that you open yourself, `lo` is still down.

## Your turn

In `lab.sh`, use `ip` commands to do these steps:

- create a veth pair with the ends `veth0` and `veth1`;
- give `veth0` the address 10.1.1.1/24 and `veth1` the address 10.1.1.2/24;
- bring both ends up.

Press **Run**, which runs `python run.py`. It builds your network, lists the
interfaces, and pings 10.1.1.2 across the cable. To try commands by hand, open
your own namespace with:

```bash
unshare -Urn bash
```

Your script leaves both ends in the same namespace. A ping there does not use the
cable, because the kernel answers its own addresses itself. So **Run** and
**Check** first move `veth1` into a namespace of its own, and then the ping must
cross. In lesson 2, you do this move yourself.

Then press **Check**. You pass when every test passes.

## Key points

- `ip link add ... type veth peer name ...` creates a veth pair, and both ends
  exist at once.
- `ip addr add` gives an address with a prefix length, and `ip link set ... up`
  brings an interface up.
- `ip -br addr`, `ip route` and `ping` do the jobs of the IOS `show` commands and
  `ping`.
- A new network namespace starts with `lo` down.

Next: lesson 2, *Lab: two hosts, one cable*, moves one end of the cable into a
second namespace.
