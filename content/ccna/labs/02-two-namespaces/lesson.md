---
title: "Lab: two hosts, one cable"
summary: You move one end of a veth pair into a second network namespace. Containers on your machine usually get their networking this way.
order: 2
files: [lab.sh]
run: python run.py
hints:
  - "Start a second namespace and keep it alive: `unshare -n sleep 60 &`, then `peer=$!`. The namespace exists as long as that process does."
  - "`ip link set veth1 netns $peer` moves one end into the other namespace. You name that namespace by the pid of a process in it."
  - "After the move, veth1 is gone from your namespace. Configure it with `nsenter -t $peer -n ip addr add 10.1.1.2/24 dev veth1`."
  - "Also run `nsenter -t $peer -n ip link set veth1 up`. The far end must be up too, and it is easy to forget the end that you cannot see."
---

## What you'll learn

With both ends in one namespace, you can learn the commands but you have no real
network. With one end in a second namespace, you have two hosts and a cable.
Containers usually get their network in the same way.

After this lesson you can:

- start a second network namespace and keep it alive;
- move one end of a veth pair into it;
- run commands inside the other namespace;
- check that two hosts on one link can reach each other.

Builds on: lesson 1, *Lab: a real interface*.

This lesson covers two hosts on one cable. It does not cover three hosts on a
virtual switch (lesson 3, *Lab: a bridge is a switch*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **network namespace** | a private copy of the networking stack: its own interfaces and routing table |
| **veth pair** | a virtual cable with two interfaces |
| **container** | a set of namespaces; its `eth0` is one end of a veth pair |
| **bridge** | a virtual switch on the machine that runs the containers |
| **pid** | process ID, the number of a running program; here it names a namespace |
| **background job** | a command run with `&`, so that the script carries on |
| **redirect** | `>/dev/null 2>&1`: throw the output away, so that nothing waits for it |
| **standard output** | where a program prints |
| **point-to-point link** | a cable between exactly two hosts |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python run.py` | builds your `lab.sh` network in a private namespace and tests it |

### Linux commands (in `lab.sh`)

| Command | What it does |
|---|---|
| `unshare -n sleep 60 >/dev/null 2>&1 &` | starts a sleeping process in a new network namespace |
| `peer=$!` | saves the pid of the last background job |
| `ip link set veth1 netns $peer` | moves an interface into that namespace; its address is lost |
| `nsenter -t $peer -n COMMAND` | runs one command inside that namespace |
| `ip link add`, `ip addr add`, `ip link set ... up` | the same as in the last lab |
| `ip netns exec` | does the same job for namespaces that have names, and needs root (the administrator account) |

---

One namespace with two interfaces is useful for learning the commands. Two
namespaces joined by a cable make a network. A **network namespace** is a private
copy of the networking stack, and a **veth pair** is a virtual cable.

This is also almost exactly how container networking works. A **container** is a
set of namespaces. Its `eth0` interface is one end of a veth pair. The other end
stays on the machine that runs the container, usually attached to a **bridge** (a
virtual switch). When you have built this by hand, the Docker networking
documentation is much clearer.

## Keeping a namespace alive

A namespace exists while something is in it. The usual way is to leave a sleeping
process there. You then use its **pid** (process ID) to name the namespace:

```bash
unshare -n sleep 60 >/dev/null 2>&1 &
peer=$!
```

The `&` makes a **background job**, so the script carries on. The **redirect**,
`>/dev/null 2>&1`, matters more than it looks. A background job shares your
**standard output**, the place where a program prints. A tool that reads that
output waits for *every* program that holds it to finish. Without the redirect,
a tool that collects your script's output waits until the sleep ends.

`$!` is the pid of the last background job. That sleeping process is now the only
one in a new network namespace. Every other command refers to the namespace
through `$peer`.

## Moving an interface

```bash
ip link set veth1 netns $peer
```

The interface **leaves your namespace completely**. `ip -br addr` no longer shows
it, because it now belongs to the other side. This catches people out. The move
throws away any address that you set before it. So configure the interface after
the move, not before.

## Reaching in

```bash
nsenter -t $peer -n ip addr add 10.1.1.2/24 dev veth1
nsenter -t $peer -n ip link set veth1 up
```

`nsenter -t <pid> -n` runs one command inside the network namespace of that
process. It does by hand what `ip netns exec` does for namespaces that have
names. That command needs root (the administrator account), so this lab uses pids
instead.

## What you have built

You have two hosts on a **point-to-point link**, a cable between exactly two
hosts. It is like the link between the two routers in the static routing lesson,
made real. That link used a /30, and this one uses a /24:

```
[ your namespace ]                 [ peer namespace ]
   veth0 10.1.1.1/24  <========>  veth1 10.1.1.2/24
```

A ping across it is real **ICMP**, the protocol that `ping` uses. **ARP** first
finds the hardware address of the other end. Then a request goes out of one end,
and the answer comes back. If you get the mask wrong, or leave one end down, it
can fail for the same reasons as on real hardware.

## Your turn

In `lab.sh`, do these steps:

- create the veth pair `veth0` and `veth1`;
- start a second namespace and save its pid in a variable called `peer`;
- move `veth1` into it;
- give `veth0` the address 10.1.1.1/24 and `veth1` the address 10.1.1.2/24, and
  bring both up.

Press **Run**, which runs `python run.py`. It lists the interfaces in both
namespaces and pings across the cable. Then press **Check**. The tests also check
that the far end really is in another namespace. You pass when every test passes.

## Key points

- A namespace stays alive while a process is in it, and `$!` gives you the pid of
  that process.
- `ip link set veth1 netns $peer` moves an interface, and its old address is
  lost.
- `nsenter -t $peer -n` runs a command inside the other namespace.
- Both ends need an address in the same subnet, and both must be up.

Next: lesson 3, *Lab: a bridge is a switch*, joins three hosts with a virtual
switch.
