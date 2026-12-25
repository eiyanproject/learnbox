---
title: "Boss: The branch office"
summary: Three routers with no configuration between a PC and a server. Address them, route them, and protect the server.
order: 4
files: [r1.ios, r2.ios, r3.ios]
run: python lab.py
challenge:
  boss: true
  minutes: 30
  xp: 500
  requires:
    xp: 900
---

## Chapter 0: the words in this lesson

Here are the words and commands that this challenge uses. Read them first, or
come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **default route** | `0.0.0.0 0.0.0.0`: where traffic goes when no more exact route matches |
| **static route** | a route you type in yourself |
| **LAN** | the local network behind a router |
| **standard access list** | an ACL (list of permit and deny rules) that matches only the source address |
| **outbound** | applied to traffic that leaves an interface |
| **implicit deny** | every ACL ends by denying whatever no rule permitted |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | runs the pings between the PC and the server |

### IOS commands

| Command | What it does |
|---|---|
| `interface`, `ip address`, `no shutdown` | sets addresses |
| `ip route 0.0.0.0 0.0.0.0 NEXT-HOP` | a default route |
| `ip route NETWORK MASK NEXT-HOP` | a route to one LAN |
| `access-list 10 permit NETWORK WILDCARD` | a standard ACL entry |
| `ip access-group 10 out` | applies it outbound on an interface |

---

Three routers came out of their boxes this morning. Before the time ends, the
branch PC must reach the server, and nothing else may reach it.

## The network

```text
PC1 --- g0/0 [R1] g0/1 === g0/1 [R2] g0/2 === g0/2 [R3] g0/0 --- SRV
```

| Device | Interface | Address |
|---|---|---|
| PC1 | | 172.16.1.10/24, gateway 172.16.1.1 |
| R1 | g0/0 | 172.16.1.1/24 |
| R1 | g0/1 | 10.1.12.1/30 |
| R2 | g0/1 | 10.1.12.2/30 |
| R2 | g0/2 | 10.1.23.1/30 |
| R3 | g0/2 | 10.1.23.2/30 |
| R3 | g0/0 | 172.16.9.1/24 |
| SRV | | 172.16.9.10/24, gateway 172.16.9.1 |

## The task

Write all three configurations from nothing.

1. **Addresses.** Give every interface in the table its address and the right
   mask, and switch it on.
2. **Routing, with static routes.** R1 and R3 are at the ends of the chain.
   Give each of them one default route towards R2 and no other route. R2 is in
   the middle and needs one route to each LAN.
3. **Protect the server.** On R3, write standard access list `10`. Only the
   branch LAN, 172.16.1.0/24, may reach the subnet of the server. Apply the list
   **outbound** on g0/0. It must stop a ping from R2 itself and let a ping from
   PC1 through.

PC1 and SRV must be able to ping each other in both directions, through all
three routers. `python lab.py` runs those pings.
