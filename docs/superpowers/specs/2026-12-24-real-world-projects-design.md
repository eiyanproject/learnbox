# Real World Projects: Microblog and linkding - design

Date: 2026-12-24. Branch `real-world-projects`, from main `06ad79d`.
Status: approved by the owner. Parts 1 and 2 (the category, project steps, PostgreSQL, Redis, all 16 Microblog steps) are built; parts 3 and 4 follow.

## Why

The owner feels that separate snippets of Python give no clear picture of
real programming. They want to learn on real web apps from GitHub, with
connected codebases, databases and APIs.

The owner decided:

- its own category, **Real World Projects**, with **Python Projects** inside
  it, so projects in other languages can be added beside it later;
- both apps, in this order: Microblog from 0, then linkding through tickets;
- a mix of building from 0, tickets, planted bugs and missing parts.

## Goals

- One codebase per app that carries on from step to step.
- A real PostgreSQL database, Redis, background jobs, an API and Git.
- The learner opens the running app in a browser.
- Every step is checked, and nobody can get stuck for good.
- A second language can be added without new app code for the category.

## Non-goals

- No JavaScript lessons. The apps' own JavaScript is used as it is.
- No Docker or cloud deployment. The last Microblog step runs the app the way
  a server would, on the same box.
- No projects in other languages yet.
- The existing `python/projects` section (watchpost) stays where it is.

It has failed if steps feel like separate snippets, or if a mistake in an
early step blocks a later one.

## The apps

| | Microblog | linkding |
|---|---|---|
| Source | `miguelgrinberg/microblog`, MIT | `sissbruecker/linkding`, MIT |
| What it is | posts, followers, private messages | a bookmark manager in daily use |
| Stack | Flask, SQLAlchemy, Redis + RQ | Django, REST framework, Huey |
| Size | 3 to 34 Python files in 23 chapters | about 9,300 lines without tests |

Tried on 2026-12-24 in containers, with Python 3.15.3, PostgreSQL 16, and
current library versions:

- **Microblog**: its 4 tests pass; register, log in, post and API token work.
  Exporting posts returns 500, because RQ 3 has no `job.get_id()`. That is a
  real "an upgrade broke it" bug, and becomes a step.
- **linkding**: 1,366 of 1,380 tests pass and 1 is skipped. The other 13, all
  in `test_assets_service.py`, pass when that file runs alone. They fail only
  when 6 test processes run at once.
- The full linkding suite took 175 s, over the 120 s check limit. A check runs
  the ticket's tests and a small regression set, never the full suite.
- Memory: Microblog with its worker about 245 MB, linkding with its worker
  about 170 MB, Redis 8 MB, PostgreSQL 142 MB with default settings.
- 17 past linkding fixes can be taken out of today's code cleanly.

Only the code is reused. Microblog's tutorial text is not covered by its
licence, so every lesson is written new. Both licences go in
`THIRD-PARTY-NOTICES.md` and stay in the project folders.

## Approaches

1. **Both apps, in order** (chosen): covers from 0 and joining an existing
   codebase. The learner meets two web frameworks.
2. Microblog only: shorter, but never a large codebase someone else wrote.
3. linkding only: closest to a job, but a steep start and nothing from 0.

For carrying code forward:

1. **One shared project folder** (chosen): the learner's own code carries on.
   Needs a change to learnbox.
2. A finished copy per step, as watchpost does: no change to learnbox, but the
   learner's work is thrown away at every step.

## What the learner sees

```text
Tracks              Python, Rust, AWS, ...
Real World Projects
  Python Projects
    1. Microblog - build it from 0
    2. linkding - join the team
    3. Connect them
```

A step's page is the usual one: text, editor, terminal, **Run**, **Check** and
hints. A project step adds:

- **Files**: a list of every file in the project. Any text file opens.
- **Open app**: opens the running app in a new browser tab.
- **Catch up**: replaces the project with a finished version of everything
  before this step. The learner's version is kept on a Git branch first.
- A label: Build, Missing parts, Bug or Feature.

Steps are open in any order. Opening one whose earlier steps are not passed
says so and offers **Catch up**.

## The steps

Each is one sitting. Titles and order may shift a little while writing.

### 1. Microblog: 16 steps

| # | Step | Kind |
|---|---|---|
| 1 | A page in the browser: a request and its answer | Build |
| 2 | Templates | Build |
| 3 | Forms, and why input is checked | Build |
| 4 | A PostgreSQL database, models and the first migration | Build |
| 5 | Log in and register: password hashes and sessions | Missing parts |
| 6 | Profile pages | Build |
| 7 | Error pages and logs: find a crash from its log | Bug |
| 8 | Followers: many-to-many tables and joins | Missing parts |
| 9 | Posts and pages of results | Build |
| 10 | Password reset with a signed token; mail goes to a local inbox | Missing parts |
| 11 | Split one large module into blueprints | Build |
| 12 | Search with PostgreSQL full-text search | Build |
| 13 | Private messages and notifications | Missing parts |
| 14 | Background jobs: the export that an upgrade broke | Bug |
| 15 | A JSON API with tokens | Build |
| 16 | Run it like production: gunicorn, settings, health check, logs | Build |

Left out of the original: Elasticsearch (too heavy; step 12 replaces it),
translation (needs an outside account), Heroku, Docker and Vagrant.

### 2. linkding: 17 steps

The project starts with all its bugs and gaps already in place, like a real
backlog. No ticket changes files under the learner.

| # | Step | Kind |
|---|---|---|
| 1 | The tour: follow one bookmark from click to database to worker | Read |
| 2 | Run the tests, read a failure, make a first commit | Read |
| 3 | Links without `https://` open the wrong page (`cbc8618`) | Bug |
| 4 | Tags show in a different order each time (`cb0301f`) | Bug |
| 5 | The RSS feed crashes on empty values (`560769f`) | Bug |
| 6 | The first letter of tags is highlighted wrongly (`70734ed`) | Bug |
| 7 | Page links break behind a proxy (`0c18b83`) | Bug |
| 8 | Files with Japanese names cannot be uploaded (`6985d56`) | Bug |
| 9 | Importing creates duplicate bookmarks (`30510d3`) | Bug |
| 10 | Import fails on PostgreSQL only (`a6b3675`) | Bug |
| 11 | Security: a page anyone can open without logging in (`62091c4`) | Bug |
| 12 | The search parser | Missing parts |
| 13 | Auto-tagging rules, including ports (`7572aa5`) | Missing parts |
| 14 | A slow list: find and remove repeated queries | Bug |
| 15 | A new column: model, migration, form and API | Feature |
| 16 | A new API endpoint with permissions and tests | Feature |
| 17 | A new background job, shown in the settings page | Feature |

The commits in brackets are the real fixes. Each ticket is written as a user's
report: what they did, saw and expected. The learner writes a failing test
first from step 9 on. After a pass, the page shows how the project really
fixed it. If a bug turns out not to show itself in today's code, one of the
other clean fixes takes its place.

### 3. Connect them: 3 steps

A third, small codebase the learner writes from 0 as a proper Python package:

1. A client for linkding's API: tokens, timeouts and retries.
2. A sync job: new bookmarks with the tag `share` become Microblog posts, never
   twice, even when the job stops halfway.
3. A command-line tool with settings, tests and logs, running on a timer while
   both apps run.

## How it is built

### Content

- Track id `real-python`, `title: Python Projects`, `group: projects`. The
  home page shows tracks of that group under **Real World Projects**, as it
  does for Misc. A later language is another track with the same group. These
  tracks keep the normal track page, and count in the totals.
- Sections `microblog`, `linkding`, `connect`. XP 200 a step. It gets a badge,
  its `words.md`, and pytest grading.
- `content/real-python/_projects/<name>/` holds the starting code.
- A lesson with `project: <name>` works in the shared folder. Its folders:
  `start/` (new files the step brings), `solution/` (finished files) and
  `tests/`.
- **A step never overwrites a file that already exists.** Missing parts come in
  new files, or are in the starting code from the first day.
- The finished state of step N is the starting code plus `start/` and
  `solution/` of steps 1 to N. Catch up and `verify` both use this.

### Workspace

- `~/learn/real-python/<project>/`, or the same under a profile's folder. All
  steps of a project share it. All access stays in `internal/workspace`.
- It is a Git repository with one starting commit and no upstream history,
  because that history holds the answers.
- Git runs as the learner, through the sandbox.
- **Reset** and **Catch up** first commit everything to a branch named
  `backup/<step>-<time>`, so nothing is lost.
- The file list shows files Git tracks or would track, so `.env`, caches and
  uploads stay out. Large and binary files do not open.

### Checks

- As today: a copy of the project plus hidden tests, run by pytest.
- Tests use a separate database, never the one the learner is using.
- A ticket's tests never depend on another ticket being fixed.
- Tests need no internet.

### Services on the box

- Debian's PostgreSQL and Redis packages, as their own systemd units outside
  the learner's limits, each with its own memory cap. PostgreSQL gets small
  buffers. Both listen on local sockets only.
- The learner's account connects without a password and can create databases.
  Each profile gets its own databases.
- Each app has its own Python environment under the toolchain folder, on the
  same Python as the lessons. Libraries are the newest at each update. A quick
  start-up test runs first, and if it fails the previous environment stays.
- `install.sh --no-projects` skips all of it. The steps then say why they
  cannot run.
- linkding's JavaScript and CSS are built once by the installer.

### Opening the app

- The apps listen on fixed ports, 5000 and 8000. **Open app** goes to the same
  address as learnbox with that port, so it works at home and over Tailscale.
- It does not work at `learnbox.eiyanproject.com`. There the button says so.
- The app is never served from learnbox's own address: a bug in a practice app
  could then control learnbox, which can open a shell.
- The interactive web debuggers stay off. They would let anyone on the home
  network run code on the box.
- linkding's features that fetch from the internet are off by default.

### Failure cases

- Database or Redis down: the step names the service that is not answering.
- Port in use: **Run** names the program using it and how to stop it.
- Too little disk: the existing limit refuses the check with a message.

## Proof that it works

- `learnbox verify real-python`: for every step, the finished state passes,
  and the state before it fails.
- For each linkding ticket: only its own tests change from fail to pass.
- Go tests for the shared folder, Catch up, the file list and path safety.
- A full install in a Debian 13 systemd container with the real limits:
  2 GB, both apps, both workers and a check running, with Listen in use.
- Every step done by hand once in the browser before it is called finished.

## Order of work

Each part is verified and pushed to `main` before the next.

1. **Foundation and first steps**: the category, shared projects, Files, Open
   app, Catch up, PostgreSQL, and Microblog steps 1 to 5. The owner tries it.
2. Microblog steps 6 to 16, and Redis.
3. linkding, steps 1 to 17.
4. Connect them, steps 1 to 3.

Each part updates the README, notices, vault notes and curriculum counts.

## Calls made while writing, for the owner to check

- Starts after Python Beginner. Later ideas, such as decorators, are explained
  when they first appear.
- PostgreSQL's major version is Debian's; everything else is the newest.
- 36 steps in all, about the size of the Python lessons from Beginner to
  Advanced.
- Text, file and button names follow the *Writing content* checklist.

## Left to the builder

Exact service memory caps (measured in part 1), the look of the file list
within the existing style, the regression set for each ticket, and which
functions become the missing parts.
