---
title: Standard access lists
summary: Permitting and denying by source address, the implicit deny that catches everyone else, and where to apply the list.
order: 1
files: [edge.ios]
run: python lab.py
hints:
  - "Keep the working NAT configuration from section 4, lesson 1. Add the filter to it."
  - "`access-list 20 deny 192.168.10.12 0.0.0.0` blocks PC2. The wildcard 0.0.0.0 means that every bit must match, so it names exactly that host. `host 192.168.10.12` says the same and is easier to read."
  - "Follow it with `access-list 20 permit any`, or the implicit deny at the end blocks PC1 too."
  - "Apply the list with `ip access-group 20 in` on Gi0/0, which is inbound on the interface where the traffic arrives."
---

## What you'll learn

A router that only forwards traffic lets anyone reach anything. An access list
tells it what to let through and what to drop. The exam asks you to read these
lists and to say where they go.

After this lesson you can:

- write a standard access list that permits or denies by source address;
- predict the effect of the implicit deny and of the order of rules;
- apply a list to an interface in the correct direction and place.

Builds on: section 4, lesson 1, *NAT and the address you actually leave with*.

This lesson covers standard lists. It does not cover lists that match the
destination or protocol (lesson 2, *Extended access lists*).

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **access list (ACL)** | an ordered list of permit and deny rules |
| **first match wins** | the first rule that matches decides; the router does not read the later ones |
| **standard ACL** | numbered 1-99 or 1300-1999; matches the source address only |
| **implicit deny** | the `deny any` at the end of every list, which you cannot see |
| **wildcard** | a mask for matching addresses; `0.0.0.0` matches exactly one address |
| **`in`** / **`out`** | traffic that arrives on / leaves the interface, as the router sees it |
| **close to the destination** | where a standard list goes |
| **NAT** | address translation, which already works in this lab |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python lab.py` | applies your configuration to the lab topology and runs the pings |

### IOS commands

| Command | What it does |
|---|---|
| `access-list 20 deny 192.168.10.12 0.0.0.0` | denies one host |
| `access-list 20 permit any` | permits everything else |
| `interface GigabitEthernet0/0` then `ip access-group 20 in` | applies list 20 to arriving traffic |
| `show access-lists` | lists the rules and how many packets matched each |

---

An **access list** (ACL) is an ordered list of permit and deny rules. The router
tests a packet against each rule in turn. The **first match wins**, and the
router does not read the rules after it.

## Standard lists match the source only

```
access-list 20 deny 192.168.10.12 0.0.0.0
access-list 20 permit any
```

A **standard ACL** has a number from 1 to 99, or from 1300 to 1999. It can only
ask *who sent this*. It cannot ask where the packet is going, or what protocol
it uses. This limit decides where you put it.

The last part of the first line, `0.0.0.0`, is a **wildcard mask**. In it, 0
means "must match" and 1 means "any". So `0.0.0.0` matches exactly one address.

## The implicit deny

Every access list ends with a `deny any` that you cannot see. This is the
**implicit deny**. It is not shown in the configuration, and it is always there.

It causes the most common ACL mistake. A list that permits one thing blocks
*everything else*, including traffic that you did not mean to filter. Say you
write:

```
access-list 30 permit 192.168.10.11 0.0.0.0
```

You have not only permitted one host. Where you apply this list, you have denied
every other host on the network. Perhaps you wanted that, but you must know that
you said it.

## Order matters

The router reads rules from top to bottom. A broad permit before a specific deny
means that the deny is never reached:

```
access-list 40 permit any               <- matches everything
access-list 40 deny 192.168.10.12 0.0.0.0   <- never reached
```

Always put specific rules first and general rules last.

## Where to apply it

```
interface GigabitEthernet0/0
 ip access-group 20 in
```

A list does nothing until you apply it to an interface. `in` and `out` are from
the **router's** point of view. `in` is traffic that arrives on the interface,
and `out` is traffic that leaves it.

The usual advice is to put a standard list **close to the destination**. It can
only match the source. Near the source, it would block that source from
everything, not only from the thing that you wanted to protect.

## Your turn

The `edge` topology has working NAT. In `edge.ios`:

1. Add an access list numbered 20. It must stop **PC2** (192.168.10.12) from
   reaching the internet, and PC1 must still work.
2. Apply the list inbound on Gi0/0.

The NAT configuration is already in the starter file. Add your lines to it, and
do not replace it.

`show access-lists` is a command for the console. This simulator lists the rules
there, but it does not count the packets that match.

Press **Run** to apply the files and ping the server from both PCs. The PC2 ping
shows `UNREACHABLE`, and that is correct here. Then press **Check**. You pass
when every test passes.

## Key points

- A standard list matches the source address only, and the first match wins.
- Every list ends with the implicit deny, so add `permit any` when the rest must
  pass. Put specific rules first.
- `ip access-group 20 in` filters arriving traffic. A standard list goes close to
  the destination.

Next: lesson 2, *Extended access lists*, also matches the destination and the
protocol.
