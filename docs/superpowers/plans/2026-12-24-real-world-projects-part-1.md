# Real World Projects, part 1 - Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans.
> The owner's standing rule: built natively in one session, never by subagents.

**Goal:** the Real World Projects category, shared project folders with Files,
Open app and Catch up, PostgreSQL, and Microblog steps 1 to 5.

**Architecture:** a lesson with `project:` works in one shared Git folder per
project. `internal/project` composes the state of any step from content, runs
Git and PostgreSQL commands as the learner, and is used by the HTTP API and by
`verify`. Each project has its own Python environment, chosen per process.

**Tech Stack:** Go, Vite + TypeScript, pytest, Flask 3, SQLAlchemy 2,
Alembic, psycopg 3, Debian 13's PostgreSQL.

**Spec:** `docs/superpowers/specs/2026-12-24-real-world-projects-design.md`

## Global Constraints

- Learner tools start through `Sandbox.Spawn`; learner files go through
  `internal/workspace` (`os.Root`).
- A step never overwrites a file that already exists.
- Nothing the learner wrote is lost: Catch up commits to `backup/<step>-<time>`.
- Tests use the database `microblog_check`, never the learner's.
- PostgreSQL and the app: local sockets only for PostgreSQL; the app on port
  5000; interactive debugger off; the app never on learnbox's own origin.
- No version is pinned; PostgreSQL's major version is Debian's.
- Lesson text follows the vault's *Writing content* checklist.

## Changes to the spec's words

- `start/` is the existing `starter/` folder name.
- Reset and Catch up do the same thing in a project, so there is one button.
- Redis arrives with part 2, which is the first to use it.
- `.env` is written by learnbox from `project.yaml`, because it names the
  profile's own database and must not be in Git.

## Review Focus

1. The learner deleted or broke `.git`: Catch up still works, and the old
   folder moves to `.reset-backups`.
2. A file name from the browser such as `../x`, `.git/config` or a symlink out
   of the project: refused.
3. The learner's own migration ids differ from the finished version's: after
   Catch up the database is fresh and `flask db upgrade` works.
4. The app is still running from another step's page: steps share one terminal,
   and Run stops the old server first.
5. PostgreSQL is down, or `--no-projects` was used: the page and Check say so.

---

### Task 1: Content model

**Files:** `internal/content/project.go`, `project_test.go`, `content.go`.

**Produces:** `Lesson.Project string` (`project:`), `Lesson.Step string`
(`step:` build | missing | bug | feature | read), `Lesson.Remove []string`;
`type Project{Name, Title string; Port int; Env map[string]string; Database
*Database; Dir string; Lang string; Steps []*Lesson}`,
`Database{From int; Migrate string}`; `(*Library).Project(l) *Project`;
`(*Project).Before(l) []*Lesson`.

- [ ] Tests: loads a project and orders its steps; unknown project, unknown
  `step:` and a bad `remove:` path each fail with the lesson's name.
- [ ] Implement; `go test ./internal/content` passes; commit.

### Task 2: Shared workspace and `internal/project`

**Files:** `internal/workspace/workspace.go`, `project.go`, tests;
`internal/project/project.go`, tests; `internal/sandbox/sandbox.go`.

**Produces:** `Manager.Rel` returns `<base>/<lang>/<project>` for a project
lesson; `Manager.Compose(p, l, rel, finished bool) error`;
`sandbox.ProjectsDir`, `Sandbox.ProjectEnv(name) []string`,
`Sandbox.ProjectPython(name) (string, error)`;
`project.Service{Open, CatchUp, Files, Status}`.

- [ ] Tests: compose at step N is code + starters + solutions - removals;
  Open brings a step's new files once and never overwrites; Catch up keeps the
  old work on a branch; a broken `.git` moves the folder aside; Files hides
  ignored files; bad names are refused.
- [ ] Implement; tests pass in the Go container with git; commit.

### Task 3: Checks and verify

**Files:** `internal/runner/runner.go`, `cmd/learnbox/main.go`.

- [ ] Project checks run pytest from the project's environment, with
  `_projects/<name>/checks/` copied in before the step's tests.
- [ ] `verify`: the finished state passes, and the state at the step's start
  must fail at least one test; commit.

### Task 4: HTTP API and page

**Files:** `internal/httpapi/project.go`, `server.go`, `terminal.go`,
`internal/term/term.go`; `web/src/components/project.ts`, `api.ts`,
`pages/lesson.ts`, `pages/home.ts`, `styles/app.css`.

**Produces:** `GET .../project` (status, files), `POST .../catch-up`, a
`project` object in the lesson reply, terminal id `project/<lang>/<name>`.

- [ ] Go tests for the routes; type check and web tests pass; commit.

### Task 5: Installer

**Files:** `scripts/install-projects.sh`, `scripts/install.sh`.

- [ ] PostgreSQL with small settings and a memory cap, the learner's role, the
  Python environment built beside the old one and swapped in after a smoke
  test, `--no-projects`; shellcheck clean; commit.

### Task 6: Microblog steps 1 to 5

**Files:** `content/real-python/`, `THIRD-PARTY-NOTICES.md`.

- [ ] Track, words, project, five steps with tests, hints and solutions.
- [ ] `learnbox verify real-python` passes; commit.

### Task 7: Prove it, document it, ship it

- [ ] Full install in a Debian 13 systemd container with 2 GB; verify; each
  step done in the browser; Catch up, Open app and a stopped PostgreSQL tried.
- [ ] README, notices, vault notes; push to `main`.
