---
title: NAT and the address you actually leave with
summary: Why a private address cannot cross the internet, and how a whole office shares one public address.
order: 1
files: [edge.ios]
run: python lab.py
hints:
  - "First mark which side is which: `ip nat inside` on Gi0/0 (the LAN side) and `ip nat outside` on Gi0/1 (towards the ISP). NAT does nothing until it knows this."
  - "EDGE needs a default route out: `ip route 0.0.0.0 0.0.0.0 203.0.113.1`."
  - "An access list chooses which hosts are translated: `access-list 1 permit 192.168.10.0 0.0.0.255`."
  - "Then add `ip nat inside source list 1 interface GigabitEthernet0/1 overload`. The word `overload` makes it PAT: many hosts share one address, told apart by port number."
---

## What you'll learn

The computers in an office use private addresses, and the internet drops those.
The router at the edge must change the address on each packet that leaves. The
exam tests how this works and what each address is called.

After this lesson you can:

- explain why a private address needs NAT to reach the internet;
- mark the inside and outside interfaces, and choose static NAT or PAT;
- name the four NAT addresses that the exam asks about;
- configure PAT and a default route on an edge router.

Builds on: section 1, lesson 1, *Interfaces and addresses*, and section 1,
lesson 4, *Static routes, and the return path*.

This lesson covers NAT for traffic that leaves your network. It does not cover
how access list rules work (section 5, lesson 1, *Standard access lists*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **RFC 1918** | the standard that sets the three private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 |
| **private address** | an address that the public internet drops |
| **NAT** | changes the address on a packet as it leaves |
| **inside** / **outside** | the interfaces that face your network / the rest of the world |
| **static NAT** | one private address always maps to one public address |
| **PAT** (NAT overload) | many hosts share one public address, told apart by source port |
| **dynamic NAT** | public addresses come from a pool, which can run out |
| **source port** | the port number that a connection leaves from |
| **inside local**, **inside global**, **outside global**, **outside local** | your host's private address / your host's address as the outside sees it / the far server's real address / the far server's address as the inside sees it |
| **ISP** | internet service provider |
| **default route** | `0.0.0.0 0.0.0.0`: the route for everything else, towards the ISP |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `ip nat inside`, `ip nat outside` | marks which side an interface is on |
| `ip nat inside source static 192.168.10.11 203.0.113.10` | static NAT |
| `access-list 1 permit 192.168.10.0 0.0.0.255` | chooses which hosts are translated |
| `ip nat inside source list 1 interface GigabitEthernet0/1 overload` | PAT with the address of that interface |
| `ip route 0.0.0.0 0.0.0.0 203.0.113.1` | the default route |
| `show ip nat translations` | shows the current translations |

---

Nobody on the internet can reply to 192.168.10.11. RFC 1918 sets aside three
ranges for private use: 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16. Every
router on the public internet drops packets for these addresses.

So a packet from the office must leave with a different address. **NAT**
(network address translation) is this change of address.

## The boundary

NAT does not know which of your interfaces faces the world until you tell it:

```
interface GigabitEthernet0/0
 ip nat inside
!
interface GigabitEthernet0/1
 ip nat outside
```

The **inside** interface faces your network, and the **outside** interface faces
the world. A correct NAT statement can do nothing at all. The most common reason
is that these two marks are swapped, or that one is missing.

This simulator still translates if you leave out `ip nat inside`, but a real
router does not. The check still asks for both marks.

## Two ways to translate

**Static NAT** maps one private address to one public address, permanently:

```
ip nat inside source static 192.168.10.11 203.0.113.10
```

Use it for a device that people must reach *from* outside, such as a web server.
This simulator accepts the command, but it does not translate traffic that comes
in to the public address. A ping with this example gets no reply in the lab.

**PAT** (port address translation, also called NAT overload) shares one public
address between all hosts. The router tells them apart by **source port**, the
port number that a connection leaves from:

```
access-list 1 permit 192.168.10.0 0.0.0.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

The first line is an access list, a list of rules that here chooses the hosts.
`0.0.0.255` is a **wildcard mask**: 0 means "must match" and 1 means "any". So
the list matches every address from 192.168.10.0 to 192.168.10.255.

Read the second line like this: hosts that match list 1 and leave through Gi0/1
share the address of Gi0/1. The word `overload` makes it many-to-one. Without
it you have **dynamic NAT**: each host takes its own address from a pool, and
addresses run out when the pool does.

Almost every home and office connection uses PAT. It is why thousands of devices
can share one public address.

This simulator translates every host that leaves through the outside interface.
It does not check the access list or the word `overload`. A real router needs
both.

## The vocabulary the exam uses

The exam gives each address a name with two parts:

| Term | Means |
|---|---|
| Inside local | the private address, as your host knows it |
| Inside global | your host's address as the outside sees it |
| Outside global | the real address of the far server |
| Outside local | the far server's address as the inside sees it |

"Inside" or "outside" says whose address it is. "Local" or "global" says from
which side you look at it.

## Why the ping fails without it

Turn NAT off, and the echo request (the ping message) still reaches the server.
The ISP forwards it towards 8.8.8.8 without a problem. It is the **reply** that
fails. The ISP has no route back to 192.168.10.11, and on the real internet it
would not use one. Half of the path works, and this simulator reports exactly
that failure.

## Your turn

The `edge` topology has two PCs behind the router EDGE, then an ISP router, and
a server at 8.8.8.8. The ISP router is already configured.

Configure these two interfaces in `edge.ios`:

| Interface | Address | Role |
|---|---|---|
| GigabitEthernet0/0 | 192.168.10.1/24 | inside |
| GigabitEthernet0/1 | 203.0.113.2/30 | outside |

Both interfaces must be switched on. Add a default route towards 203.0.113.1,
and add PAT so that both PCs can reach the server.

`show ip nat translations` is a command for the console. This simulator shows
only your NAT settings there, not one line for each connection.

Press **Run** to apply the files and ping the server from both PCs. Then press
**Check**. You pass when every test passes.

## Key points

- The internet drops private addresses, so the reply cannot come back without
  NAT.
- `ip nat inside` and `ip nat outside` mark the sides. Static NAT maps one to
  one, and PAT (`overload`) shares one address by source port.
- Inside and outside say whose address it is. Local and global say from which
  side you look.
- PAT needs an access list, the `overload` statement and a route towards the ISP.

Next: lesson 2, *DHCP, NTP and logging*, hands out addresses and keeps records.
