# learnbox

A private, self-hosted learning platform for programming and security. Each
lesson is an explanation on the left and a real workspace on the right: a
code editor over a real `bash` terminal, hidden tests behind a **Check**
button, and hints when you're stuck. Everything runs in one small container
on my home network. Built with Claude Code.

## What it does

- **Eleven tracks** written for this project: Python, Rust, C, C++, C#, Java,
  MATLAB, CCNA (networking labs), Security, Programming mindset and AWS.
- **AWS without an account:** the real AWS CLI against a local emulator, plus
  certification-style practice exams.
- **Real World Projects:** whole web apps from GitHub, built and changed the way
  a team does it: one codebase in Git, a PostgreSQL database, and the running
  app open in your browser. First: Microblog, from an empty folder to an app
  with search, background jobs and an API, in 16 steps.
- **Projects:** a real Python program, a service monitor, with a few functions
  removed for you to write. It grows over four stages.
- **Practice:** ~130 Python and ~90 Rust exercises imported from
  [Exercism](https://exercism.org) (MIT licence).
- **The official Python tutorial** from python.org, readable beside the terminal.
- **Quizzes and timed mock exams**, including the written tests for a
  Japanese driving licence and the second-class electrician licence.
- **Listen:** lessons read aloud by a local text-to-speech service.
- **Game layer:** XP, levels, badges and a coding "arena".
- **Profiles:** a few people share one box, each with their own progress.

```
 browser ─HTTP/WebSocket─▶ learnbox (Go)
                            ├─ terminal: bash in a PTY as an unprivileged user
                            ├─ lessons: text, files, Check (pytest / cargo test), hints
                            ├─ Listen ─unix socket─▶ learnbox-tts (Python)
                            └─ web front end (TypeScript + Vite)
                           every shell and check runs in a cgroup with memory/process limits
```

**Safety:** learner code runs as a separate unprivileged user with resource
limits; file writes can't be redirected by planted symlinks; Host-header and
Origin checks block DNS-rebinding and cross-site attacks. Outside the LAN it
sits behind Cloudflare Access, and the app verifies the Access token itself.

**Stack:** Go · TypeScript · Vite · Python · Rust · PostgreSQL · Redis · xterm.js · WebSocket ·
cgroups v2 · Proxmox LXC · GitHub Actions

## Repository layout

| Folder | What's in it |
|---|---|
| [`cmd/`](cmd/) | The server's entry point |
| [`internal/`](internal/) | Go packages: API, lessons, runner, sandbox, quizzes, game |
| [`web/`](web/) | The TypeScript front end |
| [`content/`](content/) | All lessons, exercises, hidden tests and quiz banks |
| [`lib/`](lib/) | Helpers the lessons use: AWS lab, network lab, test harnesses |
| [`tts/`](tts/) | The text-to-speech service behind Listen |
| [`scripts/`](scripts/) | Create, install and update the container |
| [`docs/`](docs/) | Remote access, design notes, the full write-up |

## Configuration

Settings live in `/etc/learnbox.env` on the container (root-only; `install.sh`
writes it once and never overwrites it). [`learnbox.env.example`](learnbox.env.example)
lists every key with its default and no secrets: `LEARNBOX_ADDR`,
`LEARNBOX_ALLOWED_HOSTS`, `LEARNBOX_ACCESS_*`, the `*_MAX` limits,
`LEARNBOX_CHECK_TIMEOUT`, `LEARNBOX_MAX_SESSIONS`, `LEARNBOX_IDLE_TIMEOUT`,
`LEARNBOX_MIN_FREE_MB` and `LEARNBOX_TTS_*`. `.env` is git-ignored; never commit
a filled-in copy. `scripts/check-env-example.sh` fails if the example and
`install.sh` drift apart.

Full technical details (curriculum, deploy, writing lessons):
[docs/DETAILS.md](docs/DETAILS.md).
