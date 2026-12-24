<!-- Full technical write-up. The short overview is the repo's README.md. -->

# learnbox

A private learning platform for programming and security. Each lesson is an
explanation on the left and a real workspace on the right: a code editor over a
real `bash` terminal, hidden tests behind a **Check** button, and hints when you
are stuck. Everything runs in one small LXC on your own network.

- **Eleven tracks**, written for this project: Python, Rust, C, C++, C#, Java,
  MATLAB, CCNA, Security, Programming mindset and AWS (see [Curriculum](#curriculum))
- **AWS without an account**: the real AWS CLI against a local emulator, with
  certification practice exams
- **Practice**: ~130 Python and ~90 Rust exercises imported from [Exercism](https://exercism.org) (MIT)
- **Misc**: things that are not programming, as question banks with timed mock
  exams - the written tests for a Japanese driving licence, and for the
  second-class electrician licence (第二種電気工事士)
- **Profiles**: a few people can share one box, each with their own progress
  and files - picked from a list, no login
- **Terminal**: a free scratch shell with `python`, `cargo` and `git`

Python runs from `print()` to metaclasses, asyncio, a mini ORM and a capstone
key-value store. Rust runs from `cargo run` to unsafe, a hand-written async
executor, FFI and a concurrent TCP server.

Styling follows the *Recipe Catalog Terminal* Claude Design canvas: cyan as the
one accent, magenta for passed work, amber for shortfalls, Chakra Petch and IBM
Plex Mono. Dark and light themes.

## Curriculum

### Python

**Beginner** (12, practice drills in the text from lesson 3 on) — Hello, Python; Variables and numbers; Functions; Strings; Making decisions; Loops; Lists and tuples; Dictionaries and sets; Comprehensions; Errors and exceptions; Files and data; Classes

**Intermediate** (10) — Functions in depth; Scope and closures; Decorators; Iterators and generators; The collections toolbox; Dataclasses and enums; Context managers; Modules and packages; Regular expressions; Recursion and algorithms

**Advanced** (10) — Inheritance, properties and ABCs; The data model; Descriptors and __slots__; Type hints and protocols; Functional tools; Generators in depth; Threads and futures; asyncio; Exceptions in depth; Performance

**Pro** (10) — Metaprogramming; Command-line tools; Testing strategy; Multiprocessing; An async network server; Memory and weak references; Build a mini ORM; Structured logging and context; A plugin architecture; Capstone: a persistent key-value store

**Projects** (4) — `watchpost`, a service monitor that grows over four stages, one after each level: the uptime report; the outage finder; the live monitor; the monitoring tool. Each stage is a complete program of 9 to 16 files with 7 parts removed; the program names the next missing one when it runs, and Check tests each on its own, then the whole program

**Exam - Certification** (6) — Six papers for the Python 3 Engineer Certification Basic Exam, weighted the way the real paper is: numbers, strings and lists; control flow and functions (the heaviest section); data structures; errors and exceptions; a standard library tour; modules, classes and I/O

**Exam - Review** (4) — Cumulative exams over the Beginner section, topics arriving mixed and unlabelled: values, text and decisions; collections and comprehensions; functions and failure; a class that saves itself

**Official Tutorial** (17) — The Python Tutorial from python.org (3.15.3), its own wording, chapter by chapter beside the terminal, with a LearnBox word list opening each chapter so unfamiliar words show their meaning. Reading only: no tests, no XP, and not counted in the track's progress. `scripts/import-python-tutorial.py` makes the lessons and says how to bring in a newer version


### CCNA

Networking for the CCNA 200-301 exam, configured with real IOS commands against
a simulator in `lib/netlab`. Lessons hand you `.ios` config files and are graded
on whether packets actually get through - including the return path, so a route
configured in one direction only fails the way it does on real kit.

**1. Network Fundamentals** (4) - Interfaces and addresses; Routing between two subnets; Subnetting without a calculator; Static routes and the return path

**2. Network Access** (4) - VLANs and access ports; Trunks between switches; Router on a stick; Layer 3 switching with SVIs

**3. IP Connectivity** (3) - OSPF in one area; How a router chooses; First hop redundancy with HSRP

**4. IP Services** (2) - NAT and the address you actually leave with; DHCP, NTP and logging

**5. Security Fundamentals** (3) - Standard access lists; Extended access lists; Port security and hardening the access layer

**6. Automation and Programmability** (1) - JSON, REST and talking to a controller

**Labs on real Linux** (3) - A real interface; Two hosts, one cable; A bridge is a switch

The labs leave the simulator behind and use the actual kernel: veth pairs,
network namespaces and bridges, with real ARP and real ICMP. They run inside
`unshare -Urn`, so they need no privileges and cannot touch the container's own
networking. Check what your kernel allows with `netlab ns`; the lessons skip
rather than fail where something is unavailable.

Explore a topology interactively from any terminal:

```bash
netlab topologies
netlab console two-routers R1
```

### Java

Java from the command line to the Oracle certifications and back to building
things, compiled and run for real with `javac` and the JUnit console launcher -
no Maven, no Gradle.

**Environment** (2) - javac, java and the classpath; Packages, imports and structure

**Silver** (8) - Primitives, casting and operator traps; Strings, immutability and StringBuilder; Control flow and switch; Arrays, multidimensional arrays and varargs; Methods, overloading and objects; Inheritance, overriding and interfaces; Exceptions, finally and try-with-resources; Wrappers, autoboxing and dates

**Silver - Practice exam** (4) - Types and flow; Strings, arrays and equality; Objects, inheritance and dispatch; Exceptions and the core APIs

**Gold** (8) - Generics and wildcards; The collections framework; Lambdas and functional interfaces; Streams; Optional; Threads, executors and safe sharing; Files, paths and NIO.2; Modules, annotations and reflection

**Gold - Practice exam** (3) - Generics and collections; Streams, lambdas and Optional; Concurrency, I/O and metadata

**Applied** (4) - Modelling a domain with types; Building a small service; Tests that let you change things; Capstone: a command line tool

### C

**Environment** (1) - The compiler, the linker and the binary

**Beginner** (6) - Types, sizes and integer behaviour; Pointers; Strings are arrays with a rule; Structs and how they are laid out; malloc, free and who owns what; Files, streams and checking every call

**Intermediate** (4) - Function pointers and dispatch tables; The preprocessor, and what a macro is not; Linked lists and the pointer-to-pointer idiom; Bits, masks and flags

**Advanced** (4) - A generic vector over void*; A hash table; Arena allocation; Capstone: a tokenizer

### C++

**Environment** (1) - What C++ adds, and what it keeps

**Beginner** (5) - vector, string and the range-for; Classes, constructors and RAII; Copies, moves and references; Templates, lambdas and the algorithms; Smart pointers and ownership

**Intermediate** (4) - Operator overloading; Runtime polymorphism; Reporting failure - exceptions, optional and expected; Iterators and ranges

**Advanced** (4) - A container with iterators; Concepts and constraints; Work done at compile time; Capstone: an expression evaluator

### C#

**Environment** (1) - The SDK, a project and the CLR

**Beginner** (3) - Classes, properties and records; Lists, dictionaries and the collection interfaces; LINQ

**Intermediate** (4) - Interfaces and generics; Records and pattern matching; Null, and when to throw; Delegates and events

**Advanced** (4) - Iterators and laziness; async and await; Structs and spans; Capstone: a log report

C and C++ are graded by `lib/ctest/ctest.h`, a single-header framework; C# by
`lib/csharp/LearnboxTest.cs`. Neither needs a package manager at check time.

### MATLAB

Aimed at the **MathWorks MATLAB Associate** (MLA-C01).

**Environment** (2) - MATLAB, and the engine under these lessons; Scripts, functions and the workspace

**Beginner** (6) - Arrays and indexing; Matrices, and the dot that changes everything; Logical indexing; Control flow; Function handles; Plotting

**Intermediate** (5) - Cell arrays and structs; Tables; datetime and duration; categorical; Importing and cleaning

**Advanced** (4) - Vectorisation; Errors and debugging; Text processing; Capstone: a readings report

**Associate - practice exam** (4) - The language and arrays; Importing and organising; Analysis and visualisation; Programming and debugging

The engine is **GNU Octave**: MATLAB is licensed per seat and has no headless
install. Octave runs the same core language, and `lib/octave` supplies the four
types it lacks - `string`, `table`, `datetime` and `categorical` - plus the
`lbx_*` grading harness, which emits the same JUnit XML as the other tracks.
`lib/octave/tests/run-all.sh` is that library's own regression suite.

One difference cannot be hidden: Octave has no string *literal*, so `"hi"` is a
char array there and lessons write `string('hi')` explicitly. Each shim's header
states where else it diverges. `install.sh --no-octave` skips the lot (620MB).

### Security

A hands-on cybersecurity track, from pure beginner to an advanced level, built
attack-then-defend: understand how something is attacked, then detect and fix
it. Every lab runs **inside this container and touches nothing outside it** -
the one rule the track opens with, since permission, not technique, is what
separates security work from a crime.

**Environment** (2) - the lab and the rule; reading bytes

**Foundations** (4) - encoding is not encryption; hashing and integrity; how passwords are stored and attacked; file permissions

**Cryptography** (6) - randomness; stream ciphers and nonce reuse; block modes; public-key RSA and Diffie-Hellman by hand; the certificate chain of trust

**Web security** (7) - the HTTP request; SQL injection; XSS; broken access control; path traversal; command injection; a vulnerable app to harden

**Network security** (6) - packets and ports; reading a capture; port scanning; ARP and DNS spoofing; a firewall rule engine

**Forensics** (6) - log analysis; magic bytes; metadata; hidden data; carving; timeline reconstruction

**Reading binaries** (5) - what an ELF is; strings and symbols; reading disassembly; dangerous patterns; the stack and overflows (stops at understanding, not exploitation)

**Defence and detection** (6) - hardening; detection rules; alert triage; file integrity monitoring; least-privilege review; incident response

**Challenges** (6) - unguided, mixed-topic problems pulling the whole track together

The whole track is pure-Python standard library and needs no extra toolchain:
the real tools (nmap, tcpdump, gdb, exiftool) are described for the free
terminal, but every graded lab reimplements their core, so a lesson can be
checked deterministically and nothing reaches outside the box. Each lab targets
a program that lives on `localhost` here, put there to practise on.

### Programming mindset

How to think while programming, practised in Python because the subject is not
the language.

**Thinking about problems** (2) - Decomposing a problem; From examples to rules

**Debugging and evidence** (2) - Reading the error; Hypotheses and bisection

**Craft** (2) - Naming and small functions; Knowing when to stop

### Rust

**Beginner** (12, each with practice drills in the text) — Hello, cargo; Variables and types; Control flow; Ownership; Borrowing and slices; Structs and methods; Enums and match; Option and Result; Vec, String and HashMap; Traits; Iterators and closures; Generics and lifetimes

**Intermediate** (10) — Modules and visibility; Designing errors; Traits in depth; Implementing iterators; Smart pointers; Patterns in depth; Strings and text; Closures in depth; Collections in depth; Lifetimes in depth

**Advanced** (10) — Threads; Channels; Shared state; Generics and typestate; Declarative macros; Conversions; Trees, graphs and Weak; I/O and files; A tokenizer and parser; Trait objects and dynamic dispatch

**Pro** (10) — Unsafe Rust; Futures by hand; A tiny executor; Atomics and lock-free code; Memory layout and allocation; Zero-copy parsing; FFI: calling C and being called; Designing a library API; Advanced traits; Capstone: a concurrent TCP server

### AWS

Amazon Web Services from the command line, with the **real AWS CLI** pointed
at **moto**, an emulator of the AWS APIs running inside the box: no account,
no credentials, no bill, and nothing sent to the real AWS. Each hands-on
lesson is a script, `setup.sh`; **Run** empties the sandbox account and runs
it, and **Check** runs it against a fresh emulator and inspects what it built.

**1. Foundations** (8) - The CLI and your sandbox account; IAM users, groups and the root user; Writing IAM policies; Roles and temporary credentials; S3 objects, versioning and lifecycle; Locking down a bucket; A VPC from scratch; Security groups and an instance

**2. Networking in depth** (4) - NAT gateways, one per AZ; Network ACLs that deny; VPC endpoints; Peering and private DNS

**3. Compute and scaling** (3) - Launch templates and user data; An Application Load Balancer; Auto Scaling groups

**4. Databases** (3) - RDS done right; DynamoDB, designed by access pattern; A cache that survives an AZ

**5. Serverless and messaging** (4) - Queues and dead letters; Fan-out with SNS; Lambda, fed by a queue; Events and workflows

**6. Operations and infrastructure as code** (3) - Logs, metrics and alarms; An audit trail and config rules; Infrastructure as code with CloudFormation

**7. Encryption, secrets and governance** (3) - KMS key policies and envelope encryption; Secrets Manager and Parameter Store; Organizations and service control policies

**8. Containers, DNS and the edge** (5) - ECR repositories; An ECS service on Fargate; An EKS cluster; Route 53 routing; CloudFront in front of a private bucket

**9. CI/CD** (2) - CodeBuild and CodePipeline; Lambda canaries with CodeDeploy

**Exam practice** - original multiple-choice questions written from AWS
documentation, one topic per exam domain, and a timed mock exam per
certification, weighted like its exam guide and scored out of 1,000 - 65
questions in 130 minutes with a pass at 720 for the associates, 75 questions
in 180 minutes with a pass at 750 for the professionals:

| Exam | Questions | Domains (questions in the bank) |
|---|---|---|
| Solutions Architect - Associate (SAA-C03) | 329 + 325 | secure 95, resilient 86, high-performing 79, cost-optimized 69, plus the open practice bank |
| Developer - Associate (DVA-C02) | 84 | development 27, security 21, deployment 20, troubleshooting 16 |
| CloudOps Engineer - Associate (SOA-C03) | 398 | monitoring 81, reliability 81, automation 81, security 77, networking 78 |
| Solutions Architect - Professional (SAP-C02) | 97 | organizational complexity 25, new solutions 29, continuous improvement 24, migration 19 |
| DevOps Engineer - Professional (DOP-C02) | 98 | SDLC automation 22, IaC 17, resilience 14, monitoring 15, incident response 13, security 17 |

Besides questions written for learnbox, the banks include openly licensed
(MIT) questions whose authors wrote them as original practice material, each
credited on its topic page and in its reference, with the licences in
[THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md):

- SAA-C03: an **open practice bank** of 325 questions from
  [aws-saa-tips](https://github.com/BerkayCakibey/aws-saa-tips) (Berkay
  Cakibey), as its own topic with its own 65-question mock exam.
- SOA-C03: 325 questions from
  [aws-cloudops-engineer-associate](https://github.com/zghanw/aws-cloudops-engineer-associate)
  (zghanw), 65 per domain, merged into the domains and the mock exam.
- SAA-C03, DVA-C02, SAP-C02, DOP-C02: 229, 8, 16 and 17 questions from
  [aws-trainer](https://github.com/renehmj/aws-trainer) (Reneh Majnounian),
  merged into the domains and the mock exams.

Other banks found on GitHub were copies of real exam questions (exam dumps)
or had no licence, so they are not included.

In the terminal, `aws ...` starts a private emulator on 127.0.0.1 the first
time and keeps it until `awslab stop`; `awslab reset` empties it, `awslab run
setup.sh` rebuilds it from a lesson's script, and `awslab given vpc` builds
an earlier lesson's end state for a later one (`--show` prints the commands it
stands for). The emulator does not run code: Lambda functions are stored, not
invoked, so the Lambda lesson tests its handler directly.

The CLI (1.46) and moto (5.2) are pinned and installed in their own venv,
`/opt/learnbox-toolchain/aws`; `install.sh --no-aws` skips them (about
450MB). `lib/awslab` is the sandbox: the `aws` and `awslab` wrappers, `lab()`
for checks, and a small IAM policy evaluator (the emulator has none) that
also judges common Condition operators against a request context and
evaluates SCPs level by level. `lib/awslab/cli.config` makes CLI v1 treat
URL-like parameter values as text, as v2 does.

Where the emulator does not keep a setting, the lesson says so and the check
reads the learner's own file instead (CloudFront's origin access control) or
the step moves to a call the emulator does keep (an ECS service's
deployment circuit breaker is set with `update-service`). Decrypting under a
multi-Region KMS key fails in moto, so the KMS lesson replicates a second
key rather than the one it decrypts with.


### Real World Projects: Python Projects

Whole web apps from GitHub instead of snippets. The steps of a project share
**one folder**, a Git repository that grows from step to step, with a real
PostgreSQL database and the running app in a browser tab. Each step says what
kind of work it is: Build, Missing parts, Bug, Feature or Read. Best started
after Python Beginner. Its own category, so other languages can get theirs.

**Microblog** (16) - a small social network, after Miguel Grinberg's
[Microblog](https://github.com/miguelgrinberg/microblog) (MIT): A page in the
browser; Templates; Forms; A real database; Logins (six functions a colleague
left unwritten); Profile pages; Error pages and logs (a user's report of a
crash); Followers; Posts and pages of results; Password reset; Blueprints;
Search with PostgreSQL; Private messages; Background jobs with Redis (exports
that a library upgrade broke); A JSON API; Run it like production with gunicorn


### Misc: Japanese driving test

Practice for the written tests of a Japanese ordinary car licence, kept apart
from the programming tracks under **Misc**. About 400 true/false questions in
English with the Japanese underneath, each with the rule behind the answer and
where it is written.

**Rules of the road** (3) - Signals and officers' signals; Where a car drives, and who goes first; Signs and road markings

**Driving in traffic** (6) - Speed, stopping and braking; Signalling, lane changes and the horn; Overtaking; Intersections; Pedestrians and cyclists; Railway crossings

**Stopping and parking** (2) - Where you may not stop or park; Meters, leaving the car, and automatics

**Full licence topics** (5) - Before you drive; The car, its load, and the forces on it; Hills, bends, night and bad weather; Expressways; Accidents, breakdowns and earthquakes

**Hazard scenarios** (2) - Scenarios in town; Scenarios on the open road

Three ways to use it:

- **Study by topic**: notes, then the topic's questions with the answer and the
  reason after each one. Getting every question in a topic right marks it done.
- **Mock exam**, in the real formats: the provisional test (仮免) is 50
  true/false at 2 points in 30 minutes; the full test (本免) is 90 true/false
  at 1 point plus 5 scenario questions at 2 points in 50 minutes. Both pass at
  90 of 100. No feedback until you submit, the clock survives a reload, and
  running over time is a fail.
- **Mistakes review**: everything you got wrong, anywhere, until you answer it
  right twice in a row.

The questions are written for this project from the National Police Agency's
Rules of the Road (交通の方法に関する教則, as amended 2024-11-13), not copied
from any question bank. The real test shows pictures of signs and scenes; here
the common signs are shown (linked from Wikimedia Commons, so they need an
internet connection) and each scenario is drawn from above by the app itself,
with its description underneath. Treat it as practice, not as legal advice: check
anything that matters against the 教則 itself.

### Misc: Second-class electrician (第二種電気工事士)

Practice for the written test (学科試験) of Japan's second-class electrician
licence, and the Japanese used in electrical work. 288 original four-option
questions in English and Japanese, with the options in Japanese first.

**Electrical theory** (4) - Ohm's law and DC circuits; Wire resistance, power and heat; AC circuits and power factor; Three-phase circuits

**Wiring design** (3) - Supply systems and voltage drop; Allowable current and feeders; Branch circuits

**Equipment, materials and tools** (3) - Wires, pipes and their parts; Tools and which job they are for; Breakers, motors and lighting

**Installation work** (3) - Earthing and leakage breakers; Which wiring method fits which place; Installation rules and joints

**Inspection and law** (2) - Testing finished work; The laws an electrician works under

**Wiring diagrams** (3) - Reading the symbols; From single-line to full wiring diagrams; Counting wires and choosing joints

**Practical test** (1) - The practical test

The mock exam is 50 questions in 120 minutes and passes at 60 of 100: 30
general questions, then 20 on wiring diagrams. The app does not draw wiring
diagrams, so those questions describe the circuit in words.

The law questions were checked against the texts on e-Gov (2026-12-24). The
figures from the 電気設備の技術基準の解釈 were not checked against METI's own
file. Treat the course as practice, not as a guide to doing electrical work.


## How it works

```
browser ──HTTP / WebSocket──▶ learnbox (Go, runs as root, systemd)
                                ├─ /api/term      bash in a PTY, as `learner`
                                ├─ /api/lessons   lesson text, workspace files, check, hint, reset
                                │    └─ …/narration, …/audio   Listen ──unix socket──▶ learnbox-tts
                                ├─ /metrics /healthz /readyz           (Python, own user, on demand)
                                └─ web/dist       Vite + TypeScript frontend
                              cgroup: learnbox.service/
                                ├─ app/           the service
                                └─ learner/       every shell and check: memory.max, pids.max
```

- **Workspaces** live in `/home/learner/learn/<lang>/<section>/<lesson>/`, or
  `/home/learner/profiles/<id>/learn/...` for a profile other than the first.
  The editor and the terminal work on the same files; the editor reloads files
  that change on disk.
- **Check** copies the workspace and the lesson's hidden tests to
  `~/.cache/learnbox/check/`, runs `pytest` or `cargo test` there as `learner`
  with a timeout, and parses the results per test.
- **Reset** moves the workspace to `~/learn/.reset-backups/` and restores the starter.
- **Project steps** share `~/learn/<lang>/<project>/`. Opening a step adds the
  files it brings, and never changes a file that is there. **Files** lists the
  whole project, **Open app** opens it on its own port (LAN only), and **Catch
  up** replaces the code with finished code for all earlier steps. The learner's
  version stays on a Git branch `backup/...`, and the old database is kept under
  the name `<database>_before`. Tests use a database of their own.
- **Progress** is one JSON file per profile in `/var/lib/learnbox`.
- **Terminal sessions** survive page changes: reopening a lesson reattaches to
  its shell and replays recent output.

### Listen

A **Listen** button beside a lesson's title (and on a quiz topic's study
notes) reads the text aloud, section by section, so a lesson can be followed
while doing something else. The bar under the panes has previous and next
section, play and pause, speed (0.75× to 1.5×), a quiet lo-fi **Beat** under
the voice (on by default) and close; Space and the arrow keys work while the
bar has focus. The phone's lock screen and headphone buttons work too.

- **What is read.** `internal/content/narration.go` walks the lesson's
  Markdown: each `##` is a section, headings and prose are read, code blocks
  are never read ("Code example: see the page."), inline code is spoken
  through a symbol table (`Option<&str>` is "Option of ref str"), tables and
  drills are named rather than read, and Chapter 0's glossary is its own
  section, skipped unless you go back to it. Text is cut into chunks of up to
  200 characters (120 for a section's first, so it starts sooner); longer
  ones took the voice service past its memory cap.
- **The voice.** `tts/learnbox_tts.py`, a separate service: Kokoro-82M
  (kokoro-onnx, fp16, one thread), a 50/50 blend of `af_heart` and `bf_emma`
  in British English, then ffmpeg (80 Hz–10 kHz band-pass, de-esser,
  compressor, two-pass loudness to −16 LUFS) into 32 kbit/s Opus. It runs as
  its own `learnbox-tts` user under `MemoryMax=1000M`, no swap, one core,
  `Nice=10` and no network, listens only on a Unix socket only root can open,
  is started by systemd on the first request and exits after 10 idle minutes
  (or, once quiet, if a render leaves it above 900 MB). Measured: ~840 MB
  held, 908 MB at peak.
- **Cache.** learnbox renders one chunk at a time, the one being waited for
  first, then the next few ahead. Each is stored once in
  `/var/lib/learnbox/audio`, named by a hash of the text, voice, language and
  the voice service's render id (model, voices, code, packages, ffmpeg), so
  anything that changes the sound renders afresh; the least recently played
  go past `LEARNBOX_TTS_CACHE_MB`. A second play comes straight from disk.
- **Speed.** Rendering runs at about 0.8× real time on one core, so a
  section's first chunk can take a few seconds, and at 1.5× playback can catch
  up with it ("Preparing the audio…"). Cached sections play at once.
- **English only.** Tracks with Japanese text (driving test, electrician) say so
  instead of reading; non-Latin text in other lessons is skipped.

### Profiles

The box starts with one profile, **Learner**, which owns the original
`progress.json` and `~/learn` - upgrading loses nothing, and a single person
never sees a profile prompt. Create more from the name button in the top bar.
Each profile has its own progress, its own copy of every lesson's files
(`~/profiles/<id>/learn`) and its own terminals. The browser remembers the
choice in a cookie; with several profiles and none picked, the app asks.

A profile is a preference, **not a login**. Anyone who can open the page can
pick any profile, and every profile runs as the same `learner` account, so one
person's shell can read another's files. That suits a household or a couple
of friends you trust. Strangers need real accounts - and, since the box hands
out a shell, separate system users or containers too - which this does not
attempt. Deleting a profile removes its progress and keeps its files.

### XP, levels and badges

Passing a lesson pays XP. The top bar shows your level; the medal in the rail
opens the badges page.

- **A lesson** is worth its section's `xp` in `track.yaml`: 50 for an opening
  section, rising to 150 for the hardest. Imported practice exercises pay 10 XP
  per point of Exercism's 1-10 difficulty rating instead.
- **Each hint** you reveal before passing takes 10% off that lesson, and a
  lesson never pays less than half. The hint button says what the next one
  costs. Hints read after the pass are free.
- **Level** *n* starts at 50·n·(n-1) XP - 100 XP to level 2, and each level
  100 XP longer than the last.
- **Badges** come in five families: milestones, completion (sections, tracks,
  one named badge per track), style (no hints, first try, tenth try),
  calendar (streaks, late nights, weekends) and a few secret ones that show as
  `???` until earned. A badge stays earned once it is.

Everything is computed from the progress file (`internal/game`, a pure
package), so lessons passed before this existed count in full. Calendar
badges count days in `LEARNBOX_TZ`.

### The arena

The crossed swords in the rail open the arena: each track's ladder of timed
challenges, a few rounds and then a boss.

- **Starting** a challenge starts its clock and resets its files to the
  starter. The clock is the server's, so reloading the page, or closing it,
  does not stop it. The task itself is not shown until then.
- **Winning** is passing every hidden test before the deadline. A win pays the
  challenge's XP plus up to half as much again for speed, in proportion to
  the time left. Check as often as you like; a failed check costs nothing but
  time.
- **Losing** is running out of time, or forfeiting. A loss costs no XP but
  starts a short cooldown (3 minutes, 5 for a boss) before the next attempt.
- **Unlocking**: a challenge opens when the one before it is won and its own
  requirements are met - XP earned in that track, and sometimes a badge. The
  arena lists what is still missing.
- A challenge you have won stays open to read, and you can go again for a
  better time; only a result that pays more than your best counts.
- There are no hints in the arena.

Every track has a ladder of three rounds and a boss. The Security ladder stays on the defending side -
detect a brute force, close a path traversal, harden a login.

### Safety model

One trusted user on a private network, so the goal is protecting the machine
from mistakes and from other websites, not from the user.

- The service runs as root; everything the learner runs is started as the
  unprivileged `learner` user (the kernel drops all capabilities on that switch)
  inside a cgroup with memory and process limits.
- File access inside the learner's home goes through `os.Root`, so a symlink
  planted in a workspace cannot redirect a root write outside it.
- PostgreSQL has no network port: only a local socket, where the system user
  `learner` is let in as the database role `learner`. It has its own memory cap.
- Redis, for the job queues of the projects, has no network port either, and a
  memory cap of its own. Every local user can reach its socket; it holds only
  practice jobs.
- A learner's app runs as `learner` on its own port (5000 for Microblog), never
  under learnbox's address, and with the debugger that runs code from the browser
  switched off. Other machines on the LAN can open it while it runs.
- Only IP addresses, `localhost`, the machine's hostname and
  `LEARNBOX_ALLOWED_HOSTS` are accepted in the `Host` header (DNS rebinding).
- Every non-GET request needs an `X-Learnbox: 1` header, and the terminal
  WebSocket checks `Origin` (cross-site requests from other tabs).
- Lesson Markdown is rendered with raw HTML disabled.

**Do not expose it to the internet without Cloudflare Access.** It hands out a
shell with no login of its own. LAN or Tailscale by default;
[docs/REMOTE-ACCESS.md](REMOTE-ACCESS.md) covers the protected public
hostname, where learnbox verifies the Access token itself.

## Deploy

### Create the LXC

On a Proxmox host (needs `debian-13-standard` in `local`):

```bash
curl -fsSLO https://raw.githubusercontent.com/eiyanproject/learnbox/main/scripts/create-lxc.sh
bash create-lxc.sh --ctid <id> --ip 192.168.0.<x>/24          # plan
bash create-lxc.sh --ctid <id> --ip 192.168.0.<x>/24 --yes    # create
```

It creates an unprivileged Debian 13 CT (2 cores, 2 GB RAM + 1 GB swap, 15 GB,
`nesting=1`), clones this repo to `/opt/learnbox` and runs the install. The
first install takes several minutes: it downloads the Rust toolchain, Go and
Node for the build, and both Exercism tracks.

Other flags: `--gw` (192.168.0.1), `--storage` (local-lvm), `--bridge` (vmbr0),
`--cores`, `--memory`, `--swap`, `--disk`, `--branch`.

Then open `http://<ip>:8080`. To use a hostname instead of the IP, add it to
`LEARNBOX_ALLOWED_HOSTS` in `/etc/learnbox.env` and `systemctl restart learnbox`.

### Update

On the Proxmox host:

```bash
curl -fsSLO https://raw.githubusercontent.com/eiyanproject/learnbox/main/scripts/update-lxc.sh
bash update-lxc.sh --ctid <id> --snapshot --yes
```

Or inside the CT: `/opt/learnbox/scripts/update.sh`. An update pulls, rebuilds,
refreshes the Exercism import and restarts the service. It never touches
`/home/learner` or the profile and progress files in `/var/lib/learnbox`.

### Scripts

| Script | Runs on | Does |
|---|---|---|
| `scripts/create-lxc.sh` | Proxmox host | creates the CT, clones the repo, runs `install.sh` |
| `scripts/update-lxc.sh` | Proxmox host | optional snapshot, then `update.sh` inside the CT, then the after-update check; on a failure it prints the rollback command (never rolls back itself) |
| `scripts/install.sh` | inside the CT | packages, learner user, Python venv, rustup, build, Exercism import, systemd unit |
| `scripts/install-python.sh` | inside the CT, by `install.sh` | the newest stable Python (3.15 or later) for the learner's `~/.venv`, from python-build-standalone, checked against its published SHA-256. Rebuilds `~/.venv` when the version changes and reinstalls what was in it. The AWS tools use the same Python; the voice service stays on Debian's `python3` |
| `scripts/install-projects.sh` | inside the CT, by `install.sh` | PostgreSQL, Redis, and one Python environment per project with the newest libraries. A new environment replaces the old one only after the project's `smoke.py` passes. Never touches databases |
| `scripts/update.sh` | inside the CT | `git pull --ff-only`, then `install.sh` |
| `scripts/smoke.sh <url>` | anywhere with curl | after-update check, read-only: `/readyz`, `learnbox_build_info`, the main page, `/api/tracks`, whether Listen is on. Also run by CI (`scripts/ci-smoke.sh`) and homelab's update playbook |
| `scripts/make-lofi-bed.py` | a dev machine | synthesises `web/public/listen/lofi-bed.opus`, the Beat loop (numpy; the encode command is in its docstring) |

`install.sh --no-rust`, `--no-java`, `--no-dotnet`, `--no-octave`, `--no-aws`,
`--no-projects`, `--no-exercism` and `--no-tts` skip those parts. With `--no-tts` (or an empty
`LEARNBOX_TTS_SOCKET`) the Listen player says listening is turned off.

The voice service is installed by `install.sh` with the newest kokoro-onnx,
onnxruntime and ffmpeg, and the newest kokoro-onnx release's English fp16
model and voices file, each checked against the SHA-256 the release
publishes and downloaded again only when that changes. Licences:
[THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md).

### Updates (dependencies and OS)

- **Dependencies:** `.github/dependabot.yml` opens weekly PRs for `go.mod`,
  `web/package.json`, `lib/` and `tts/` requirements, and the GitHub Actions
  pins. Not covered, so bumped by hand: the toolchains pinned in `install.sh`
  (Go, Node, moto, awscli, .NET, JUnit) and the lessons' own versions under
  `content/`. Check Go and Node against their support dates when reading a
  Dependabot batch.
- **OS:** `install.sh` installs `unattended-upgrades` (Debian security origin,
  daily, no automatic reboot). Kernel fixes come from the Proxmox host, so
  reboot or update the host for those. Verify in the CT:
  `unattended-upgrade --dry-run -v` and `systemctl list-timers apt-daily*`.
- Not done here: the other systems' repos (kakeibo Go bump, pinned base images
  for cookcatalog and web-video-editor).

### Configuration

`/etc/learnbox.env`:

| Variable | Default | |
|---|---|---|
| `LEARNBOX_ADDR` | `:8080` | listen address |
| `LEARNBOX_ALLOWED_HOSTS` | | extra hostnames, comma separated |
| `LEARNBOX_MEMORY_MAX` | `1200M` | cgroup `memory.max` for all learner processes |
| `LEARNBOX_SWAP_MAX` | `512M` | cgroup `memory.swap.max` |
| `LEARNBOX_PIDS_MAX` | `512` | cgroup `pids.max` |
| `LEARNBOX_CPU_MAX` | `150%` | cgroup `cpu.max`, as a percentage of one core |
| `LEARNBOX_MAX_SESSIONS` | `8` | terminals; the oldest detached one is evicted past this |
| `LEARNBOX_IDLE_TIMEOUT` | `4h` | detached sessions are killed after this |
| `LEARNBOX_MIN_FREE_MB` | `512` | refuse new shells and checks below this much free space |
| `LEARNBOX_CHECK_TIMEOUT` | `120s` | per check; the first Rust build of a lesson is the slow one |
| `LEARNBOX_TZ` | the container's | timezone a day is counted in for streaks and time-of-day badges, e.g. `Asia/Tokyo` |
| `LEARNBOX_ACCESS_HOSTS` | | public hostnames that must present a Cloudflare Access token |
| `LEARNBOX_ACCESS_TEAM_DOMAIN` | | `<team>.cloudflareaccess.com` |
| `LEARNBOX_ACCESS_AUD` | | the Access application's audience tag |
| `LEARNBOX_TTS_SOCKET` | `/run/learnbox-tts/tts.sock` | the voice service; empty turns Listen off |
| `LEARNBOX_TTS_VOICE` | `af_heart:50,bf_emma:50` | a Kokoro voice, or a blend as `name:weight,...` |
| `LEARNBOX_TTS_LANG` | `en-gb` | `en-gb` or `en-us` pronunciation |
| `LEARNBOX_TTS_CACHE_MB` | `500` | rendered audio kept in `/var/lib/learnbox/audio` |

Two of these are worth understanding rather than just setting:

- **`LEARNBOX_SWAP_MAX` is what makes the memory cap real.** With swap left
  uncapped a process over `memory.max` is swapped rather than killed, so it
  survives and the box crawls. Measured: a 256 MB allocation against a 64 MB
  cap succeeds with swap uncapped, and is killed with `memory.swap.max=0`.
- **`LEARNBOX_CPU_MAX` needs the `cpu` controller delegated to the container.**
  Where it is not, learnbox logs `cpu controller not delegated; learner CPU is
  uncapped` at start and `learnbox_cpu_capped` reads 0. The unit's
  `CPUQuota=180%` is the backstop; alert on the metric rather than assuming.

A hostname in `LEARNBOX_ACCESS_HOSTS` is refused (503) until the team domain and
audience are set, so a half-finished setup cannot expose a shell. See
[docs/REMOTE-ACCESS.md](REMOTE-ACCESS.md) for the full path through
Cloudflare Access, the tunnel and Caddy.

### Layout inside the CT

| Path | Owner | Purpose |
|---|---|---|
| `/opt/learnbox` | root | this repo, `bin/learnbox`, `web/dist` |
| `/opt/learnbox-toolchain` | root | Go and Node, used only to build; `python/`, the learner's Python; `projects/<name>`, each project's libraries; the other lesson toolchains |
| `/opt/learnbox-tts` | root (read by `learnbox-tts`) | the voice service's venv, `models/kokoro.onnx` and `voices.bin` with their digests, `render.id` |
| `/var/lib/learnbox` | root | `profiles.json`, `progress*.json` (one per profile), Exercism checkouts and import, `audio/` (Listen cache) |
| `/home/learner` | learner | workspaces, `.venv` (Python 3.15 or later, pytest), `.cargo` / `.rustup` |

### Monitoring

The service follows the homelab monitoring service contract: `GET /healthz`,
`GET /readyz`, `GET /metrics` on port 8080, JSON logs to stdout.

Exposing the metrics is not the same as collecting them. Register the target in
the **mon LXC** (`192.168.0.200`), not in this repo — vmagent reloads the file
within 60 s, no restart:

```bash
# in the mon LXC, appending to /srv/monitoring/targets/services.json
{ "targets": ["192.168.0.116:8080"],
  "labels": { "job": "service", "service": "learnbox", "kind": "lxc" } }
```

Confirm it landed:

```bash
curl -s 'http://192.168.0.200:8428/api/v1/query?query=learnbox_build_info' | grep -o '"commit":"[^"]*"'
```

Listen adds `learnbox_tts_*` series to the same `/metrics`, so there is no
extra target: `learnbox_tts_sidecar_up`, `learnbox_tts_renders_total{outcome}`,
`learnbox_tts_render_seconds`, `learnbox_tts_cache_hits_total`,
`learnbox_tts_cache_misses_total` and `learnbox_tts_cache_bytes`. The voice
service has its own `/healthz`, `/readyz` and `/metrics` on its socket
(`curl --unix-socket /run/learnbox-tts/tts.sock http://x/metrics`) and logs JSON
to the journal (`journalctl -u learnbox-tts`).

The host allowlist does not block this: requests to a bare IP are always
accepted, so scraping works without listing the mon LXC anywhere. Ship logs with
`setup-guest-logging.sh --only <ctid>`.

## Writing lessons

Sections are `learn` (shown as Beginner), `intermediate`, `advanced`, `pro` and
`practice` (generated from Exercism). A lesson is a directory under
`content/<lang>/<section>/<slug>/`:

```
lesson.md    front matter + Markdown explanation
starter/     copied into the workspace the first time the lesson opens
tests/       hidden tests: pytest files for Python, tests/*.rs for Rust
solution/    reference answer, overlaid on starter by `learnbox verify`
```

```yaml
---
title: Loops
summary: One line for the lesson list.
order: 6
files: [loops.py]        # editable files, in tab order
run: python -i loops.py  # what the Run button types into the terminal
hints:
  - "First hint, Markdown allowed."
  - "Second hint."
---
```

A section in `track.yaml` takes `xp:` (what each of its lessons pays, default
100) and `beginner: true` on the track's entry-level section; the track itself
takes `badge:`, the name of the badge for finishing every guided lesson in it.

#### Project steps

A lesson with `project: <name>` is a step of a project. All steps of a project
share one folder in the workspace. The project itself lives in
`content/<lang>/_projects/<name>/`:

```
project.yaml      title, port, env (lines of the .env file), database
code/             what the project starts with
checks/           conftest.py and helpers, copied beside every step's tests
requirements.txt  the libraries of its Python environment
smoke.py          run by install-projects.sh before it switches to new ones
```

Three more front matter keys: `step:` (`build`, `missing`, `bug`, `feature` or
`read`), `remove:` (files the step takes away), and `files:` lists the tabs that
open first. `starter/` holds only the files a step adds, `solution/` only what it
changes. The state at step N is `code/` plus the starter and solution of every
step before it, in the order of `order:`, so a change to one step's solution
reaches all later ones.

`database.from` is the first step with a database, and `migrate` the command that
builds its tables. `{{database}}` in `env` becomes the learner's database name.

`learnbox verify <lang>` builds each state, checks that the tests **fail** before
the step is done, then that they pass with its solution. A track with
`group: projects` is listed under Real World Projects.

#### Word hints

Every mention of a known word in a lesson, exam topic or driving topic shows its
meaning on hover (on a phone, on a tap). The meanings come from two places:

- **`content/<lang>/words.md`**, the track's shared list: the words its lessons
  use again and again. Every lesson of the track gets it, new ones included,
  with nothing to add to the lesson.
- **`## Chapter 0: the words in this lesson`** at the top of a lesson, for the
  words that lesson introduces. When both explain a word, Chapter 0 wins.

Both are Markdown tables: the word in the first column, **bold**, or in
backticks for code (a code word only matches inline code); the meaning in the
next. Two spellings of one word share a row: `| **dictionary**, **dict** | ... |`.
Plurals and capitals match by themselves, and code blocks are left alone. In a
shared list, write a meaning that is right in the whole track, and leave out
everyday words such as "check" or "set": every use of them would get a box. The
service refuses to start on a shared list with a row that has no meaning or a
word explained twice, and `TestEveryTrackHasWords` fails for a track without one.

#### Practice drills (Rust Beginner, Python from Beginner lesson 3)

A lesson may have small practice drills next to its main task. Each one sits
in the lesson text under the section it practises, as a small editor with its
own **Run**: just that drill is built and tested (by rustc, not cargo), so a
drill that does not compile never hides the others. A drill Run earns nothing
and counts no attempt; **Check** runs every drill, then the task.

Python drills work the same way with `drills.py`: each drill starts at a
`# Drill N: <task>` line, optionally followed by `# Uses: <what it
practises>`, and the hidden `tests/test_drills.py` holds tests named
`test_drill_NN_<name>` that `import drills` and call `drills.<function>`.
Before pytest runs, the file is imported on its own: a drill with a syntax
error, or one that raises while the file loads, is cut out and fails alone
with Python's message. Drills must not call each other, since a drill Run
keeps only that drill. Python lessons start drills at lesson 3, *Functions*:
a drill is tested by calling a function. The Rust details:

- `starter/src/drills.rs` (and `solution/src/drills.rs`): each drill starts at
  a `/// Drill N: <task>` line, optionally followed by `/// Uses: <what it
  practises>`; the page shows both above the drill's editor. Code before the
  first drill (types, `use` lines) is shared and shown read-only.
- `tests/drills.rs`: hidden tests named `drill_NN_<name>`, which
  `include!("../src/drills.rs")`.
- `lesson.md`: a line `::drill N` (or `::drill 3 4 5`) after a section places
  those drills there. Every drill must be placed exactly once, or the service
  refuses to start. Number drills in the order the text places them.
- `src/drills.rs` stays in `files:` but gets no editor tab. When a lesson's
  drills change (renumbered, added, removed), a learner's old copy is moved to
  `src/drills.rs.old` the next time the lesson opens and the new starter is
  copied in.

#### Writing a challenge

A track's ladder is a section with `arena: true` in `track.yaml`. Its lessons
are ordinary lesson directories - `lesson.md`, `starter/`, `tests/`,
`solution/` - with a `challenge:` block and no hints, run in `order`:

```yaml
---
title: "Round 2: Squeeze"
summary: One line for the arena list. Shown before the clock starts.
order: 2
files: [squeeze.py]
challenge:
  minutes: 15            # required
  xp: 200                # default 150, or 500 for a boss
  cooldown_minutes: 3    # default 3, or 5 for a boss
  boss: false
  requires:              # on top of "win the one before"
    xp: 600              # XP earned in this track
    badges: [beginner-1] # badge ids, see internal/game/badges.go
---
```

The summary is visible to everyone; the body, files and shell only once an
attempt has started. Write the task so it can be read in a minute, say
exactly what is returned, and give examples: the clock is the difficulty, not
the wording. The service refuses to start if a challenge asks for a badge
that does not exist.

Check that every reference solution passes (inside the CT):

```bash
LEARNBOX_CONTENT=/opt/learnbox/content /opt/learnbox/bin/learnbox verify python/learn
```

`verify` also runs the examples in a lesson's prose, so a lesson that says
"this prints 2790" is checked, not trusted. Two formats opt an example in.

A **program and its output**, in any track: a complete program in the track's
language (Python for CCNA, mindset and security) directly followed - nothing
but blank lines between - by an ` ```output ` block. `verify` compiles it the
way the lesson checks do (gcc `-std=c17`, g++ `-std=c++20`, rustc edition 2024,
single-file `java`, a net8.0 project, Octave), runs it and compares its standard
output. The learner sees the block labelled **Output**.

````markdown
```c
#include <stdio.h>
int main(void) { printf("%d\n", 6 * 7); }
```

```output
42
```
````

An **interactive transcript**, in the Python-based tracks: a ` ```pycon `
block, run as a doctest. The transcripts in one lesson share their names, top
to bottom, the way a reader follows them.

````markdown
```pycon
>>> pow(65, 17, 3233)
2790
```
````

Both run beside a copy of the reference solution, so an example can `import`
the module the learner writes. In expected output `...` matches anything, e.g.
`'...'` for a random token; trailing spaces never matter, and for MATLAB
neither does spacing (Octave lays values out differently). A program must exit
with status 0. A failure names the lesson.md line.

Blocks without one of these formats are not run: many are fragments that only
make sense in context. None of this happens in a learner's **Check**.

### Quiz tracks

A lesson with `kind: quiz` has no workspace: `lesson.md` is the topic's study
notes and `questions.yaml` beside it holds the questions. A track can be all
quiz topics (with `group: misc` it is listed under **Misc** instead of with
the courses) or mix them with ordinary lessons, as the AWS track does with
its exam practice. Japanese is required on every question only if the track
says `bilingual: true`.

The track's mock exams are declared in its `track.yaml`. Each draws **parts**
in order (or mixed, with `shuffle`), and its score is the points earned scaled
to `max`:

```yaml
exams:
  - id: hon
    title: "Full licence (本免)"
    minutes: 50
    pass: 90
    max: 100
    draw:
      - { kind: tf, count: 90, points: 1 }
      - { kind: scenario, count: 5, points: 2 }
  - id: saa
    title: "Solutions Architect - Associate (SAA-C03)"
    minutes: 130
    pass: 720
    max: 1000
    shuffle: true
    draw:                      # from: only topics whose id starts with this
      - { kind: choice, count: 20, points: 1, from: aws/saa/01-secure }
      - ...
```

```yaml
- id: pk-crossing-10m          # unique within the track
  en: "Stopping and parking are forbidden within 5 metres of a railway crossing."
  ja: "踏切とその端から前後5メートル以内の場所では、駐車も停車もしてはならない。"
  answer: false                # true is ○, false is ×
  why: "For a railway crossing the distance is 10 metres, not 5."
  ref: "教則 第5章第8節2(2)ク"   # where the rule is written
  exams: [kari, hon]           # which mock exams may draw it
  image: "https://upload.wikimedia.org/..."   # optional picture, see below

- id: sc-bus-stop
  kind: scenario               # a scene and three statements
  en: "A bus has stopped at a bus stop ahead ..."
  ja: "..."
  ref: "教則 第5章第2節6(1)"
  exams: [hon]
  statements:                  # exactly three; all three right to score
    - { en: "...", ja: "...", answer: true, why: "..." }
    - { en: "...", ja: "...", answer: false, why: "..." }
    - { en: "...", ja: "...", answer: true, why: "..." }

- id: sec-kms-cross-account
  kind: choice                 # multiple choice, options lettered A, B, ...
  en: "Account A owns a KMS key ... Which TWO steps are required?"
  options: ["...", "...", "...", "...", "..."]
  correct: [A, B]              # one letter, or several for "choose two"
  why: "..."
  ref: "AWS KMS Developer Guide: ..."
  exams: [saa]
```

`image:` is the https address of a picture shown beside the question, and
`lesson.md` can use ordinary Markdown images. Pictures are linked, never
copied into the repository: the learner's browser fetches them from the host
(the page sends no referrer), so they need an internet connection and a
question must still make sense without its picture. Link only what may be
used freely - the road signs here are public-domain files on Wikimedia
Commons.

`scene:` is a diagram of the situation, seen from above, which the browser
draws - used for the scenario questions. It is a description, not markup: a
road layout and the things on it, on a 160 x 120 grid with x to the right and
y down. "You" drive up the picture on the left, so on an ordinary road your
lane is centred on x = 66 and the oncoming lane on x = 94. A heading is in
degrees clockwise from straight up (0 up, 90 right, 180 down, 270 left).

```yaml
  scene:
    road: cross            # straight | cross | rail | merge | expressway | bend
    night: true            # also: rain, and for straight: narrow, no_sidewalk
    things:
      - { is: light, at: [136, 12], color: green }
      - { is: crosswalk, at: [43, 60], heading: 90 }   # 90: across the side road
      - { is: arrow, via: [[64, 90], [62, 74], [20, 74]] }   # where you mean to go
      - { is: moped, at: [56.5, 113], label: "moped", label_at: left }
      - { is: you, at: [65, 104], blink: left }
```

Things are `you` (exactly one), `car`, `van`, `bus`, `truck`, `ambulance`,
`moped`, `bicycle`, `person`, `child`, `elder`, `ball`, `crosswalk`,
`busstop`, `light`, `arrow` and `label`. A vehicle may have `blink: left` or
`right` and `lights: true`. Draw only what the driver could see: what is
hidden is the point of the question. `internal/quiz/scene.go` has the rules
and `web/src/components/scene.ts` the drawing.

Answers, reasons and references never leave the server until a question has
been answered. `learnbox verify <track>` checks every bank and fails if a mock
exam cannot be drawn from it. Each profile's answers, mistakes and exam history are in
`quiz.json` (`quiz-<id>.json` for added profiles) in the data directory.

## Development

```bash
go build ./cmd/learnbox                     # Linux only (PTYs, cgroups)
cd web && npm install && npm run dev        # proxies /api to LEARNBOX_API (default localhost:8080)
```

## Credits

Practice exercises: [Exercism](https://github.com/exercism) Python and Rust
tracks, MIT License, imported at install time and not redistributed here.
The Python track's Official Tutorial is the Python Software Foundation's, PSF
License Version 2: see [THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md).
Learn lessons are original to this project.
