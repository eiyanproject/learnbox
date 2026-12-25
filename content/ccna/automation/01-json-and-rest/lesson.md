---
title: JSON, REST and talking to a controller
summary: The data format that network APIs use, the HTTP verbs, and reading a device inventory without clicking anything.
order: 1
files: [api.py]
run: python -i api.py
hints:
  - "`json.loads(text)` turns a JSON string into Python data. An object becomes a dict, an array becomes a list, `true`/`false` become `True`/`False`, and `null` becomes `None`."
  - "`device_names` must keep the order of the API. A list comprehension over the list does that. Sorting would throw away information that the caller may want."
  - "`interfaces_down` reads the `interfaces` list of each device and collects the ones whose `status` is not `\"up\"`. Return `(device, interface)` tuples."
  - "`summarise` counts values by a key. Build a dict with `counts[value] = counts.get(value, 0) + 1`."
---

## What you'll learn

You can configure ten devices by hand, but not ten thousand. So devices offer an
API, and programs talk to it. The exam does not ask you to be a programmer. It
does ask you to recognise JSON, know the REST verbs and understand what a
controller does.

After this lesson you can:

- read JSON and turn it into Python data;
- say what each HTTP verb does and which ones are idempotent;
- tell the control plane from the data plane, and describe a controller;
- write functions that answer questions about a device inventory.

Builds on: section 1, lesson 3, *Subnetting without a calculator* (short Python
functions). You also need Python lists and dictionaries.

This lesson covers JSON, REST and controllers. It does not cover how to write
files for Ansible, Puppet or Chef.

## Chapter 0: the words in this lesson

Here are the words, commands and names that this lesson uses. Read them first,
or come back when a word is new to you. The lesson explains each one again
where it uses it.

### Terms

| Term | Meaning |
|---|---|
| **API** | a way for programs to talk to a device or service |
| **JSON** | the text format that network APIs return: objects, arrays, strings, numbers, `true`/`false`, `null` |
| **object** / **array** | `{...}` becomes a Python `dict` / `[...]` becomes a `list` |
| **serialise** | turn data into text |
| **YAML**, **JSON5** | similar formats that allow comments; JSON does not |
| **REST API** | a set of URLs that you act on with HTTP verbs |
| **HTTP verb** | GET reads, POST creates, PUT replaces, PATCH changes a part, DELETE removes |
| **idempotent** | doing it twice has the same effect as doing it once |
| **status code** | 2xx it worked, 4xx your mistake, 5xx the server's mistake; 401 who are you, 403 no |
| **control plane** | decides where traffic goes |
| **data plane** | carries the traffic |
| **controller-based networking** | decisions are made in one central place, such as Cisco DNA Center |
| **CLI** | command-line interface: you type the configuration on each device |
| **Ansible** | a configuration tool with no agent, which pushes changes over SSH |
| **Puppet**, **Chef** | configuration tools that pull changes, with an agent on the target |
| **agent** | software installed on the managed device |
| **payload** | the data that an API returns |
| **tuple** | a fixed group of values, such as `(device, interface)` |

### Commands (typed in the terminal)

| Command | What it does |
|---|---|
| `python -i api.py` | runs the file and leaves you at a Python prompt to try the functions |

### Python names

| Name | What it does |
|---|---|
| `json.loads(text)` | turns JSON text into Python data |
| `json.dumps(data, sort_keys=True)` | turns Python data into JSON text with sorted keys |
| `payload["devices"]`, `d.get("key")` | reads a value |
| `for d in devices:` | loops over a list |
| `collections.Counter` | counts how many times each value appears |

---

An **API** (application programming interface) is a way for programs to talk to
a device or service. You write code against the API, so one program can work
with thousands of devices.

## JSON

**JSON** is the text format that almost every network API returns. It maps onto
Python almost exactly:

| JSON | Python |
|---|---|
| object `{...}` | `dict` |
| array `[...]` | `list` |
| string | `str` |
| number | `int` / `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

```python
import json
data = json.loads(text)      # text  -> Python
text = json.dumps(data)      # Python -> text
```

Two things often catch people. JSON keys are **always strings**. JSON also has
no trailing commas and no comments. A configuration file that looks like JSON
but contains a comment is not JSON. It may be YAML or JSON5, similar formats
that allow comments.

## REST

A **REST API** is a set of URLs that you act on with **HTTP verbs**:

| Verb | Means | Idempotent |
|---|---|---|
| GET | read | yes |
| POST | create | no |
| PUT | replace | yes |
| PATCH | modify part | no (usually) |
| DELETE | remove | yes |

**Idempotent** means that doing it twice has the same effect as doing it once.
This matters because networks lose replies. Say the first reply to a POST is
lost and you POST again. You may then have created two of something. For this
reason, configuration tools prefer operations like PUT.

Every response carries a **status code**. A 2xx code means that it worked. A 4xx
code means that you got it wrong, and 5xx means that the server did. Code 401 is "who
are you", and 403 is "I know who you are and no".

## Controllers

In traditional networking, you configure each device separately. The **control
plane**, the part that decides where traffic goes, is on every device.
**Controller-based networking** moves those decisions to one place. The devices
become the **data plane**, which carries the traffic as instructed.

| | Traditional | Controller-based |
|---|---|---|
| Control plane | on each device | centralised |
| Configured by | CLI, per device | API, once |
| Consistency | up to you | enforced |
| Failure mode | one device | possibly all of them |

**CLI** means command-line interface, where you type commands on the device.

Cisco's controller is DNA Center. The exam also expects you to know Ansible,
Puppet and Chef as configuration management tools. **Ansible is agentless** and
pushes changes over SSH. Puppet and Chef traditionally pull changes, with an
**agent** (installed software) on the target device.

## Your turn

`api.py` works with a device inventory, exactly as an API would return it. That
data is the **payload**. Write these functions:

- `device_names(payload)` returns the hostnames, in the order that the API gave
  them.
- `interfaces_down(payload)` returns a `(device, interface)` tuple for every
  interface whose status is not `"up"`.
- `summarise(payload, key)` returns a dict that counts the devices with each
  value of `key`. For example, `summarise(payload, "role")` gives
  `{"switch": 2, "router": 1}`.
- `to_json(payload)` returns the payload as JSON text with sorted keys. Two equal
  payloads then always give the same text.

Press **Run** to load your file at a Python prompt, where you can call your
functions. Then press **Check**. You pass when every test passes.

## Key points

- `json.loads` turns JSON text into dicts and lists, and keys are always strings.
- GET, PUT and DELETE are idempotent. POST is not, and PATCH usually is not.
- The control plane decides and the data plane carries. A controller puts the
  decisions in one place.
- An inventory is nested data: loop over the devices, then over their interfaces.

Next: the section *Labs on real Linux* starts with *Lab: a real interface*.
