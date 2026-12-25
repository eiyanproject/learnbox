---
title: Interfaces and addresses
summary: Enter configuration mode, give a router interface an address, and switch it on. These four commands are used in every later lesson.
order: 1
files: [r1.ios]
run: python lab.py
hints:
  - "Think about where an address belongs. It belongs to one interface, so select the interface first with `interface GigabitEthernet0/0`. Then set the address, then switch the interface on."
  - "Write the subnet mask in full, not as a prefix length: `ip address 192.168.1.1 255.255.255.0`, not `/24`."
  - "Router interfaces start administratively down. Without `no shutdown`, the address is set but no traffic passes. `show ip interface brief` then says `administratively down`."
  - "You only need GigabitEthernet0/0 in this lesson. PC1 is already configured and already uses 192.168.1.1 as its default gateway."
---

## What you'll learn

A **router** passes traffic between networks. A new router passes nothing until
you give its ports addresses and switch them on. You do this in every later
lesson, and the exam expects you to type the commands without looking them up.

After this lesson you can:

- tell the IOS modes apart by the prompt;
- give a router interface an IP address and a subnet mask, and switch it on;
- use `show ip interface brief` to see why an interface is not working.

Builds on: no earlier lesson. This is the first CCNA lesson. You need to be able
to edit a file and to type a command in a terminal.

This lesson covers one router interface. It does not cover traffic between two
networks (lesson 2, *Routing between two subnets*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **router** | passes traffic between networks |
| **interface** | a network connection on a device, such as a router port. A router interface needs an address before it can carry traffic |
| **IP address** | the address of a device on a network, such as `192.168.1.1` |
| **subnet mask** (or **mask**) | `255.255.255.0`, written in full here. It shows which part of the address names the network |
| **IOS** | the operating system of Cisco devices |
| **IOS mode** | where you are in the command tree. The prompt shows it |
| **user mode** | `R1>`: you can look, but you cannot change anything |
| **privileged (enable) mode** | `R1#`: show everything, reload, save |
| **global configuration** | `R1(config)#`: change the whole device |
| **interface configuration** | `R1(config-if)#`: change one interface |
| **administratively down** | switched off in the configuration, so nobody has brought it up. Router interfaces start like this |
| **`no` form** | `no <command>` undoes a command |
| **Status** and **Protocol** | two columns: whether the port is switched on and connected, and whether the line is usable. Both must say `up` |
| **default gateway** | the router address that a PC sends traffic to when the target is in another network |
| **topology** | how the devices and cables of the lab are laid out |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |
| `netlab console one-router R1` | opens an interactive console on R1 |

### IOS commands

| Command | What it does |
|---|---|
| `enable` | user mode to privileged mode |
| `configure terminal` | privileged mode to global configuration |
| `interface GigabitEthernet0/0` | selects an interface |
| `ip address 192.168.1.1 255.255.255.0` | sets its address |
| `no shutdown` | switches it on |
| `exit`, `end` | up one level, or all the way back to `#` |
| `show ip interface brief` | the address, status and protocol of each interface |
| `show running-config` | the configuration in use now |

---

A router has ports, and each port is called an **interface**. A network cable
plugs into it. An **IP address** is the number that other devices use to reach
that port. A router interface with no address does nothing.

Giving it an address takes four commands. Every lesson after this one expects you
to type them without thinking.

## The modes

You configure a Cisco device by typing commands into **IOS**, its operating
system. IOS has **modes**. An IOS mode decides which commands you may type, and the
prompt tells you which mode you are in:

```
R1>                      user mode - look, do not touch
R1#                      privileged (enable) mode - show everything, reload, save
R1(config)#              global configuration - change the device
R1(config-if)#           interface configuration - change one interface
```

- **User mode** (`R1>`) lets you look around, but not change anything.
- **Privileged mode** (`R1#`), also called enable mode, lets you show everything,
  restart the device and save.
- **Global configuration** (`R1(config)#`) changes settings of the whole device.
- **Interface configuration** (`R1(config-if)#`) changes one interface.

You move down with `enable`, `configure terminal` and `interface <name>`. You move
back up with `exit` (one level) or `end` (all the way to `#`).

The mode matters. IOS rejects `ip address ...` typed at `R1(config)#`, because an
address belongs to an interface, not to the whole device. The mode tells IOS what
your command applies to.

## The four commands

To make a port work, you need to choose it, give it an address, and switch it on.
Before the address, you also need to know what a mask is for. An IP address has
a network part and a part for the device. The **subnet mask** shows where the
network part ends.

Here are the commands, in order:

```
enable
configure terminal
interface GigabitEthernet0/0
 ip address 192.168.1.1 255.255.255.0
 no shutdown
```

The first two commands move you to the right mode. `interface` selects the port,
`ip address` sets the address and mask, and `no shutdown` switches the port on.

Three things often catch people out:

- **The mask is written in full.** Type `255.255.255.0`, not `/24`. IOS accepts
  the short slash form in some places, but not here.
- **You must type `no shutdown`.** Router interfaces start **administratively
  down**, which means switched off in the configuration. The address is set and
  `show running-config` looks perfect, but no traffic passes. Switch ports are
  the opposite: they are on by default.
- **The `no` form undoes a command.** You type `no <command>`. `no ip address` removes the address, and
  `no shutdown` removes the shutdown. This is one idea, not two commands.

## Checking your work

To see the state of every interface at once, use this command:

```
show ip interface brief
```

It prints one line for each interface:

```
Interface               IP-Address       OK? Status                Protocol
GigabitEthernet0/0      192.168.1.1      YES up                    up
GigabitEthernet0/1      unassigned       YES administratively down down
```

The last two columns answer two different questions:

- **Status** says whether the port is switched on and has a working connection.
  `administratively down` means you have not typed `no shutdown`.
- **Protocol** says whether the line is usable.

Both must say `up`.

## Your turn

The lab uses a **topology**, a set of devices and cables, named `one-router`. PC1
and PC2 are each on their own network, with R1 between them. PC1 is already
configured with `192.168.1.10/24`, where `/24` is the short form of the mask
`255.255.255.0`. Its **default gateway** is `192.168.1.1`, the router address
that it sends traffic to.

In `r1.ios`, configure **GigabitEthernet0/0** so that PC1 can reach the router:

- address `192.168.1.1`, mask `255.255.255.0`;
- the interface up.

Leave GigabitEthernet0/1 alone. It is the subject of the next lesson.

You can also try commands by hand in a console on R1:

```
netlab console one-router R1
```

The console starts with an unconfigured router. It does not read `r1.ios`, and
what you type there is not saved to it.

Press **Run** to apply your file and ping R1 from PC1. The output says
`reachable`, or `UNREACHABLE` with the reason. Then press **Check**. You pass
when every test passes.

## Key points

- The prompt shows the mode: `>` user, `#` privileged, `(config)#` global, and
  `(config-if)#` interface.
- A router interface needs `ip address` with a full mask, and `no shutdown`.
- In `show ip interface brief`, both Status and Protocol must say `up`, and
  `administratively down` means `no shutdown` is missing.

Next: lesson 2, *Routing between two subnets*, uses the router to join two
networks.
