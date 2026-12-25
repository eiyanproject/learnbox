---
title: Subnetting without a calculator
summary: Subnet masks, network and broadcast addresses, usable host counts, and splitting a block. This is the arithmetic that the exam tests under time pressure.
order: 3
files: [subnetting.py]
run: python -i subnetting.py
hints:
  - "Python's `ipaddress` module does the hard work. `ipaddress.ip_network(f\"{ip}/{mask}\", strict=False)` accepts a dotted mask. Its result has `.network_address`, `.broadcast_address` and `.prefixlen`."
  - "In `usable_hosts`, the normal count is `2 ** (32 - prefix) - 2`, because the network and broadcast addresses cannot be used. The tests also check two exceptions: /31 has 2 usable addresses and /32 has 1."
  - "`same_subnet` is the check that a host makes before every packet. Put both addresses through the same mask and compare the two network addresses."
  - "For `split`, use `list(ipaddress.ip_network(cidr).subnets(new_prefix=n))`, and turn each result into a string with `str()` so that it compares cleanly."
---

## What you'll learn

A network is often cut into smaller subnets. To do that, you must find where each
subnet starts and ends. Many candidates fail this part of the CCNA because of
time, not because they do not follow it.

After this lesson you can:

- find the network address and the broadcast address from an address and a mask;
- count the usable hosts for a prefix, including /31 and /32;
- decide whether two addresses are in the same subnet;
- split a block of addresses into smaller subnets.

Builds on: lesson 2, *Routing between two subnets*. You also need to write short
Python functions.

This lesson covers the arithmetic of IPv4 subnets. It does not cover how routers
reach distant subnets (lesson 4, *Static routes, and the return path*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **subnetting** | splitting a range of addresses into smaller networks |
| **bit** | one binary digit, 0 or 1. An IPv4 address has 32 |
| **octet** | one of the four 8-bit numbers in an address |
| **subnet mask** (or **mask**) | shows which bits of an address name the network |
| **network part** / **host part** | the bits that the mask covers / the other bits |
| **prefix** | `/24`: how many bits the mask covers |
| **AND** | compares address and mask bit by bit. The result is 1 only where both are 1 |
| **network address** | all host bits 0. It names the subnet, and no host can use it |
| **broadcast address** | all host bits 1. It reaches every host, and no host can use it |
| **usable hosts** | the addresses that hosts can have: the total minus 2 |
| **block** | a range of addresses to divide, such as 192.168.1.0/24 |
| **borrow bits** | make the prefix longer to split a block: n borrowed bits give 2ⁿ subnets |
| **/31** | both addresses are usable, for links between two routers |
| **/32** | a single host, used for loopbacks |
| **loopback** | a virtual interface that is always up |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python -i subnetting.py` | runs the file and leaves you at a Python prompt |

### Python names

| Name | What it does |
|---|---|
| `ipaddress.ip_network("192.168.1.0/24")` | a network object |
| `ipaddress.ip_interface("192.168.1.10/24").network` | the network that an address is in |
| `net.network_address`, `net.broadcast_address` | the first and the last address |
| `net.subnets(new_prefix=26)` | splits into smaller networks |
| `str(x)` | turns an address or a network into text |

---

**Subnetting** means cutting a range of addresses into smaller networks. The
arithmetic is small. The skill is to do it in your head, correctly, under time
pressure.

## The subnet mask is a boundary

An IPv4 address is 32 **bits** (binary digits), written as four numbers called
**octets**. The **subnet mask** marks where the network part of the address stops.
The rest is the host part:

```
192.168.1.10     11000000.10101000.00000001.00001010
255.255.255.0    11111111.11111111.11111111.00000000
                 |------ network ---------|- host -|
```

Now combine the two with **AND**: keep a 1 only where both the address and the
mask have a 1. The result is the **network address**, `192.168.1.0`. It is the
first address of the subnet and names the subnet itself.

Set every host bit to 1 instead, and you get the **broadcast address**,
`192.168.1.255`. A message to it reaches every host in the subnet. No host can use
either of these two addresses. That is where the "minus 2" in the host count
comes from.

The **prefix** is the short way to write a mask: `/24` means the mask covers 24
bits. These are the prefixes to know:

| Prefix | Mask | Usable hosts |
|---|---|---|
| /24 | 255.255.255.0 | 254 |
| /25 | 255.255.255.128 | 126 |
| /26 | 255.255.255.192 | 62 |
| /27 | 255.255.255.224 | 30 |
| /28 | 255.255.255.240 | 14 |
| /30 | 255.255.255.252 | 2 |

Learn the values of the last octet: 128, 192, 224, 240, 248 and 252. Then most
questions become one subtraction. For example, 256 minus 192 is 64, so a /26
subnet holds 64 addresses.

## Two exceptions: /31 and /32

- **/31** has no network or broadcast address, by agreement. Both of its addresses
  are usable, so it is used for links between two routers.
- **/32** is a single host. It is used for **loopbacks**, virtual interfaces that
  are always up.

The "minus 2" rule applies to neither of them, and the exam has been known to ask.

## The calculation that a host makes

Before it sends a packet, a host compares its own network address with that of the
destination. It uses **its own** mask for both:

```
192.168.1.10  /24  ->  192.168.1.0
192.168.1.99  /24  ->  192.168.1.0     same subnet, send directly
192.168.2.10  /24  ->  192.168.2.0     different, send to the gateway
```

If one host has the wrong mask, it reaches some destinations and not others. This
looks like a routing problem, but it is not.

## Splitting a block

Say you have the block `192.168.1.0/24` and you need four networks. To split a
block, you **borrow bits**: you move bits from the host part to the network part.
Borrow two bits, which makes the prefix /26. You get these four subnets:

- `192.168.1.0/26`
- `192.168.1.64/26`
- `192.168.1.128/26`
- `192.168.1.192/26`

Borrowing *n* bits gives 2ⁿ subnets. Each extra bit that you borrow halves the
number of addresses in each subnet. So with two borrowed bits, each subnet has a
quarter of the addresses.

## Your turn

In `subnetting.py`, write these functions:

- `network_address(ip, mask)`: returns the network address as a string.
- `broadcast_address(ip, mask)`: returns the broadcast address as a string.
- `usable_hosts(prefix)`: returns how many addresses hosts can use. It must give
  the correct count for /31 and /32 too.
- `same_subnet(a, b, mask)`: returns `True` if the two addresses are in the same
  subnet under this mask, and `False` if not.
- `split(cidr, new_prefix)`: returns the list of subnets, as strings such as
  `"192.168.1.0/26"`. `cidr` is a block written with its prefix, such as
  `"192.168.1.0/24"`.

Press **Run** to load your file and get a Python prompt. There you can call a
function, such as `network_address("192.168.1.10", "255.255.255.0")`. Then press
**Check**. You pass when every test passes.

## Key points

- AND the address with the mask to get the network address, and set all host bits
  to 1 to get the broadcast address.
- Usable hosts are the total minus 2, except that /31 has 2 and /32 has 1.
- Two addresses share a subnet when the same mask gives the same network address.
- Borrowing *n* bits gives 2ⁿ subnets, and each extra bit halves their size.

Next: lesson 4, *Static routes, and the return path*, sends traffic to a subnet
that the router is not connected to.
