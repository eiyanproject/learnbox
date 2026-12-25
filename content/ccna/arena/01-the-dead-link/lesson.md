---
title: "Round 1: The dead link"
summary: Two routers, two LANs, and a ping that goes nowhere. Find the faults.
order: 1
files: [r1.ios, r2.ios]
run: python lab.py
challenge:
  minutes: 12
  xp: 150
  requires:
    xp: 150
---

## Chapter 0: the words in this lesson

Here are the words and commands that this challenge uses. Read them first, or
come back when a word is new to you.

### Terms

| Term | Meaning |
|---|---|
| **fault** | a mistake in the configuration; there are four |
| **`/24`**, **`/30`** | prefix lengths, the number of bits that name the network: 256 addresses / 4 addresses (a link between two devices) |
| **mask** | `255.255.255.0` for /24, `255.255.255.252` for /30 |
| **gateway** | the router address that a PC sends traffic to when the target is in another network |
| **both directions** | a ping must get there and back; the return path needs routes too |
| **`g0/0`** | short for `GigabitEthernet0/0` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | runs the pings and says where each one fails |

### IOS commands

| Command | What it does |
|---|---|
| `interface`, `ip address`, `no shutdown` | the address commands from section 1, *Network Fundamentals* |
| `ip route NETWORK MASK NEXT-HOP` | a static route |
| `show ip interface brief`, `show ip route` | shows the interfaces and the routes |

---

Someone configured this network in a hurry and went home. PC1 cannot reach
PC2, and you have twelve minutes.

## The network

```text
PC1 ---- g0/0 [R1] g0/1 ==== g0/1 [R2] g0/0 ---- PC2
```

| Device | Interface | Address |
|---|---|---|
| PC1 | | 192.168.1.10/24, gateway 192.168.1.1 |
| R1 | g0/0 | 192.168.1.1/24 |
| R1 | g0/1 | 10.0.0.1/30 |
| R2 | g0/1 | 10.0.0.2/30 |
| R2 | g0/0 | 192.168.3.1/24 |
| PC2 | | 192.168.3.10/24, gateway 192.168.3.1 |

## The task

`r1.ios` and `r2.ios` hold the configuration as it was left. There are **four
faults** in the two files together. Fix them so that:

- the configuration matches the address table;
- PC1 and PC2 can ping each other in both directions.

The PCs are correct, so do not look there. `python lab.py` runs the pings and
says where each one fails.
