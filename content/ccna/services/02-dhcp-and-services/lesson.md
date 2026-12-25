---
title: DHCP, NTP and logging
summary: "The services that help you run a network: handing out addresses, agreeing on the time, and keeping a record."
order: 2
files: [r1.ios]
run: python lab.py
hints:
  - "Put `ip dhcp excluded-address 192.168.1.1 192.168.1.10` FIRST, before the pool. Exclude the addresses that you set by hand, or DHCP will give them out again."
  - "Then `ip dhcp pool LAN`, followed by `network 192.168.1.0 255.255.255.0`, `default-router 192.168.1.1` and `dns-server 8.8.8.8`."
  - "Without `default-router`, a client gets an address but cannot leave its own subnet."
  - "Configure the interface as in section 1, lesson 1: g0/0 is 192.168.1.1/24 and needs `no shutdown`."
---

## What you'll learn

A network can carry traffic and still be hard to run. Somebody must give out
addresses, keep the clocks right, and collect the log messages. Three services
do this, and the exam asks about all three.

After this lesson you can:

- configure a DHCP pool on a router, with excluded addresses;
- explain the four DHCP messages and when a helper address is needed;
- say why devices use NTP;
- read syslog severity levels.

Builds on: section 1, lesson 1, *Interfaces and addresses*, and section 1,
lesson 2, *Routing between two subnets* (default gateway).

This lesson covers DHCP, NTP and syslog. It does not cover how private addresses
reach the internet (lesson 1, *NAT and the address you actually leave with*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **DHCP** | hands out addresses to hosts automatically |
| **pool** | the range that DHCP takes addresses from |
| **excluded address** | an address that DHCP must not give out, such as the router's own |
| **duplicate address** | two hosts with one address, which causes failures that come and go |
| **lease** | how long a host may keep its address, set in days |
| **DNS server** | turns names into addresses |
| **DORA** | Discover, Offer, Request, Acknowledge: the DHCP exchange |
| **broadcast** | a message to everyone on the subnet; Discover and Request are broadcasts |
| **helper address** | sends DHCP broadcasts on to a server in another subnet |
| **NTP** | Network Time Protocol: keeps clocks the same |
| **syslog** | sends log messages to a central server |
| **severity** | how serious a message is, from 0 (emergency, the most severe) to 7 (debugging) |
| **`logging trap`** | sets the highest level number sent: `informational` (6) sends 0 to 6 |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the ping |

### IOS commands

| Command | What it does |
|---|---|
| `ip dhcp excluded-address 192.168.1.1 192.168.1.10` | keeps a range out of the pool |
| `ip dhcp pool LAN` | creates a pool |
| `network 192.168.1.0 255.255.255.0` | the subnet of the pool |
| `default-router 192.168.1.1` | the default gateway that clients get |
| `dns-server 8.8.8.8` | the DNS server that clients get |
| `lease 7` | a seven-day lease |
| `ip helper-address ADDRESS` | sends DHCP requests on to another subnet |
| `ntp server 216.239.35.0` | sets the time source |
| `logging host 192.168.1.50`, `logging trap informational` | where syslog messages go, and which levels |

---

Three services appear on every exam and in every real network. Without them a
network works, but you cannot run it well.

## DHCP

A router can give out addresses for a subnet that it is connected to:

```
ip dhcp excluded-address 192.168.1.1 192.168.1.10
!
ip dhcp pool LAN
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 8.8.8.8
 lease 7
```

**Exclude first.** The pool covers the whole subnet. That includes the router's
own address and any server that you configured by hand.
`ip dhcp excluded-address` stops DHCP giving out an address that is already in
use. If you forget it, two devices can get the same address. This
**duplicate address** fault comes and goes, so it is very hard to find.

A pool needs `default-router` to be useful. Without it, clients get an address
but can reach only their own subnet.

This simulator does not accept `lease 7`, so leave that line out of your file.
It accepts `ip dhcp excluded-address`, but it gives out no addresses, so no test
checks the excluded range.

### DORA

A client gets its address with four messages. Learn them for the exam:

| Message | Direction | What it says |
|---|---|---|
| **D**iscover | client → broadcast | "is there a DHCP server?" |
| **O**ffer | server → client | "you can have this address" |
| **R**equest | client → broadcast | "I'll take it" |
| **A**cknowledge | server → client | "it's yours, here's the lease" |

A router does not forward broadcasts. Discover and Request are broadcasts, so a
server in another subnet never hears them. The command `ip helper-address` on
the router sends them on to that server. This simulator does not accept it.

## NTP

**NTP** (Network Time Protocol) keeps the clocks of devices the same:

```
ntp server 216.239.35.0
```

Clocks matter more than you may expect. Log messages from three devices are
useless if their times do not agree. Certificates (files that prove who a server
is) fail when the clock is wrong. Some login protocols do not work at all. This
simulator does not accept `ntp server`.

## Syslog

**Syslog** sends the log messages of a device to a central server:

```
logging host 192.168.1.50
logging trap informational
```

Each message has a **severity**, from 0 (emergency) to 7 (debugging). The
`logging trap` command sets how much is sent. Its level is the *highest number*
sent: `informational` (6) sends levels 0 to 6 and drops debugging messages.

Remember that 0 is the most severe. A smaller number means a more serious
message. This simulator does not accept either `logging` command.

## Your turn

In the `one-router` topology, do these steps in `r1.ios`:

1. Give GigabitEthernet0/0 the address 192.168.1.1/24 and switch it on.
2. Exclude the addresses from 192.168.1.1 to 192.168.1.10.
3. Create a pool called `LAN` for 192.168.1.0/24.
4. In the pool, set the router as the default gateway and 8.8.8.8 as the DNS
   server.

Press **Run** to apply the file and ping the router from PC1. Then press
**Check**. You pass when every test passes.

## Key points

- Exclude the addresses that are already in use, then create the pool with
  `network`, `default-router` and `dns-server`.
- DORA is Discover, Offer, Request, Acknowledge. A server in another subnet
  needs `ip helper-address`.
- NTP keeps clocks the same, so that log times and certificates are correct.
- Syslog severity runs from 0 (most severe) to 7, and `logging trap` sets the
  highest number sent.

Next: section 5, lesson 1, *Standard access lists*, chooses which traffic a
router lets through.
