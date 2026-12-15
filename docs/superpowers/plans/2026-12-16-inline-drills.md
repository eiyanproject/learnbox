# Inline Drills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Put each Rust Beginner practice drill inside the lesson text, under the section it practises, as a small editor with its own Run and result.

**Architecture:** A `::drill N …` line in `lesson.md` becomes an empty slot in the rendered HTML; the server checks every drill is placed exactly once and sends each drill's task and "uses" text from the starter file. The page splits the learner's `src/drills.rs` into one piece per drill, gives each piece a CodeMirror box in its slot, and saves the joined file through the existing save path. The runner and drill endpoint do not change.

**Tech Stack:** Go (goldmark, `internal/content`, `internal/workspace`), Vite + TypeScript + CodeMirror 6 (`web/`), Rust lesson content, `node --test` for the pure split/join module.

**Spec:** `docs/superpowers/specs/2026-12-16-inline-drills-design.md`

## Global Constraints

- Scope: the 12 lessons in `content/rust/learn/`. No other track changes.
- Lesson Markdown stays rendered with raw HTML disabled (CLAUDE.md).
- Bad content is a start-up failure: an unplaced, unknown or twice-placed drill stops the service from loading lessons.
- `src/drills.rs` stays in each lesson's `files:` (the workspace refuses files not listed there); it gets no side-editor tab.
- A drill Run earns nothing and counts no attempt (unchanged endpoint `POST /api/lessons/{id}/drills/{n}`).
- The learner's old `src/drills.rs` is replaced by the new starter only when its drill numbers/functions no longer match the starter, and the old file is kept as `src/drills.rs.old`, never deleted.
- Python edits write LF (`open(..., newline="\n")`); after editing `web/src/styles/app.css`, check its braces balance.
- Everything is verified in a local Docker copy before pushing; one push to `main` at the end.

## Review Focus

1. A learner deletes or edits a `/// Drill N:` line from the terminal → that box shows "This drill's `/// Drill N:` line is missing from src/drills.rs. Reset the lesson to get it back." and the other boxes still work (Task 3 test `missing marker`, Task 4 box state).
2. A compiler error names `src/drills.rs:18` → the box's gutter shows the file's real line numbers, so line 18 is visible in that box (Task 4).
3. Editing a box then pressing Check or Run before the debounce fires → the run sees the new text (flush first; Task 4).
4. The learner edits `drills.rs` in the terminal while a box has unsaved typing → the box keeps the typing (same rule as the side editor: dirty wins; Task 4).
5. A workspace from before this change with the same drills (comments differ, no `/// Uses:` line) → kept as is, boxes still split it (Task 2 test `old comments kept`, Task 3 test `no uses line`).

---

### Task 1: Drill markers and drill text on the server

**Files:**
- Modify: `internal/content/content.go`, `internal/content/markdown.go`
- Test: `internal/content/drills_test.go` (new)

**Interfaces:**
- Produces: `type Drill struct { N int \`json:"n"\`; Name string \`json:"name"\`; Task string \`json:"task"\`; Uses string \`json:"uses,omitempty"\` }`
- Produces: `func DrillSignature(src []byte) []string` — one entry per `/// Drill N:` line, `"N fn_name"` where `fn_name` is the first `fn name(` after it; used by Task 2.
- Produces: rendered HTML slot `<div class="drill-slot" data-drills="4 5 6"></div>` in `Lesson.HTML` (Task 4 reads it).

- [ ] **Step 1: Write failing tests** in `drills_test.go`, building lesson dirs in `t.TempDir()` with `lesson.md`, `starter/src/drills.rs`, `tests/drills.rs`:
  - `TestDrillTextFromStarter`: starter has `/// Drill 1: \`plus_one(4)\` is \`5\`` then `/// Uses: the last expression` → `l.Drills[0] == Drill{1, "plus one", "`plus_one(4)` is `5`", "the last expression"}`.
  - `TestDrillNoUsesLine`: no `/// Uses:` → `Uses == ""`.
  - `TestDrillPlacement`: body with `::drill 1` and `::drill 2 3` for drills 1–3 loads.
  - `TestDrillUnplaced` (drill 3 has no marker), `TestDrillUnknown` (`::drill 9`), `TestDrillTwice` (`::drill 1` twice) → `loadLesson` returns an error naming the lesson dir and the drill number.
  - `TestDrillMarkerRenders`: `RenderMarkdown("Text.\n\n::drill 4 5\n\nMore.")` contains `<div class="drill-slot" data-drills="4 5"></div>` and no `::drill`.
  - `TestDrillSignature`: a fixture with drills 1 `plus_one`, 2 `area` (each `/// Drill N:` then `pub fn …`) → `["1 plus_one", "2 area"]`. Fixtures are inline strings, not lesson files, since Task 5 rewrites those.

- [ ] **Step 2: Run** `go test ./internal/content/ -run Drill` → FAIL (fields/functions missing).

- [ ] **Step 3: Implement.** Marker regexp `^::drill((?: \d+)+)\s*$` per body line, ignoring lines inside fenced code blocks. `readDrills` keeps reading names from `tests/drills.rs` and fills `Task`/`Uses` from `starter/src/drills.rs`; a tested drill with no starter `/// Drill N:` line is a load error. Placement check runs in `loadLesson` only when `len(l.Drills) > 0`. Rendering: after goldmark, replace `<p>::drill ([\d ]+)</p>` with the slot (digits and spaces only, so nothing injectable).

- [ ] **Step 4: Run** `go test ./internal/content/` → PASS. (Lessons still have no markers, so do not start the service yet; Task 5 adds them.)

- [ ] **Step 5: Commit** `content: ::drill markers, drill task and uses text`.

### Task 2: Replace a stale drills.rs, keep the old one

**Files:**
- Modify: `internal/workspace/workspace.go` (`Ensure`)
- Test: `internal/content/drills_test.go` (pure part)

**Interfaces:**
- Consumes: `content.DrillSignature`.
- Produces: `func DrillsStale(learner, starter []byte) bool` in `internal/content` — true when the signatures differ.

- [ ] **Step 1: Write failing tests:** `TestDrillsStale` — same functions, different comments and no `/// Uses:` lines → false (`old comments kept`); drills renumbered → true; a drill added → true; learner deleted one marker → true.
- [ ] **Step 2: Run** `go test ./internal/content/ -run Stale` → FAIL.
- [ ] **Step 3: Implement** `DrillsStale`; in `Ensure`, for an existing workspace of a lesson with drills, read `src/drills.rs` and the starter's; if stale, rename the learner's to `src/drills.rs.old` (replacing an earlier `.old`) before `copyMissing`, which then copies the new starter. Through `m.home` only (no `os.*` on learner paths).
- [ ] **Step 4: Run** `go test ./internal/...` → PASS.
- [ ] **Step 5: Commit** `workspace: swap in new drills.rs when its drills changed, keep .old`.

### Task 3: Split and join drills.rs in the browser

**Files:**
- Create: `web/src/drillsplit.ts`, `web/src/drillsplit.test.ts`
- Modify: `web/package.json` (script `"test": "node --test src/"`)

**Interfaces:**
- Produces: `interface DrillPiece { n: number; comment: string; body: string }`, `interface DrillDoc { head: string; pieces: DrillPiece[] }`, `splitDrills(src: string): DrillDoc`, `joinDrills(doc: DrillDoc): string`, `firstLine(doc: DrillDoc, n: number): number` (1-based file line where piece n's body starts).
- Rule: `comment` is the `/// Drill N:` line plus the `///` lines right after it; `body` runs to the next `/// Drill` line. `joinDrills(splitDrills(x)) === x` for any `x`. The module imports nothing (runs under plain node).

- [ ] **Step 1: Write failing tests** (`node:test`, `node:assert`) on an inline fixture: a 2-line head comment, a blank line, then drills 1–3, each `/// Drill N: …`, drill 2 also with `/// Uses: …`, then `pub fn …` and `todo!()`. Round trip, also with CRLF line ends; 3 pieces; piece 3 body starts `pub fn`; piece 2 comment is two lines, piece 1 one line (`no uses line`); without `/// Drill 2:` there is no piece 2 (`missing marker`); no markers → `head` is everything, no pieces; `firstLine` of piece 1 is 5.
- [ ] **Step 2: Run** `docker run --rm -v "$PWD/web:/w" -w /w node:lts sh -c "npm ci -s && npm test"` → FAIL.
- [ ] **Step 3: Implement** the two functions.
- [ ] **Step 4: Run** the same command → PASS.
- [ ] **Step 5: Commit** `web: split and join drills.rs`.

### Task 4: Drill boxes on the lesson page

**Files:**
- Create: `web/src/components/drillbox.ts`
- Modify: `web/src/components/editor.ts`, `web/src/pages/lesson.ts`, `web/src/styles/app.css`, `web/src/api.ts` (Drill type gains `task`, `uses`)

**Interfaces:**
- Consumes: Task 1 slot HTML and `Drill`; Task 3 `splitDrills`/`joinDrills`/`firstLine`.
- Produces: `export function codeExtensions(name: string, hooks: EditorHooks, opts: { firstLine?: number }): Extension[]` in `editor.ts`, used by both `CodeEditor.makeState` and the box. `class DrillBox { constructor(drill: Drill, hooks: EditorHooks & { onRunDrill(n: number): void }); readonly el: HTMLElement; setBody(text: string, opts: { replace: boolean; firstLine: number }): void; body(): string; setMissing(): void; setResult(r: TestResult[] | "running" | undefined): void; destroy(): void }`.

- [ ] **Step 1: Box.** Header `Drill N`, task text (inline code as code), `uses …` muted, **Run** button, editor, result line. Gutter shows `src/drills.rs` line numbers (`lineNumbers({ formatNumber })` offset by `firstLine`). Mod-Enter in a box = run that drill; Mod-s saves; Mod-Shift-Enter = Check. Result: "running…", ✓ passed, or each failing test's message in a `<pre>` (reuse `.test.drill` states).
- [ ] **Step 2: Page wiring** in `lesson.ts`, all behind `hasDrills()`:
  - After rendering the article, mount a `DrillBox` into each `.drill-slot` for each number in `data-drills`.
  - `src/drills.rs` stays in `this.files` (save state, mtime) but gets no tab; the first tab shown is the first other file.
  - A `textOf(name)` used by `flush()`: for `src/drills.rs` it is `joinDrills` of the loaded doc with each box's `body()`; other files come from `this.editor`.
  - `loadFiles`, `poll` and `reset` send `src/drills.rs` content to `loadDrills(text, replace)`, which splits it and fills each box (`setMissing()` when its piece is absent). `poll` skips it while dirty, as today.
  - `runDrill(n)`: `await this.flush()` then the existing call; result into that box.
  - Check: drill tests (`drill N …`) go to their boxes; the Results tab lists only the task's tests. Remove `practiceBox`, `paintPractice`, and the "Write a drill in src/drills.rs…" line.
- [ ] **Step 3: CSS** `.drill-box` in `app.css` (card style matching the app; editor min 3 lines, grows with content), check braces balance.
- [ ] **Step 4: Run** `docker run --rm -v "$PWD/web:/w" -w /w node:lts sh -c "npm ci -s && npm run build && npx eslint src && npm test"` → build, lint and tests pass.
- [ ] **Step 5: Commit** `web: drills in the lesson text`.

### Task 5: Place the drills in the 12 lessons

**Files (each of `content/rust/learn/01…12-*/`):** `lesson.md`, `starter/src/drills.rs`, `solution/src/drills.rs`, `tests/drills.rs`

For each lesson:
- [ ] Put `::drill …` lines after the section that teaches what each drill uses (the Practice table's "Uses" column; when unclear, after the section introducing the newest thing it uses). Several drills under one section share one line.
- [ ] If drills now appear out of order in the text, renumber so they rise top to bottom: the `/// Drill N:` line in starter and solution, and `drill_NN_` in `tests/drills.rs`, together.
- [ ] Add `/// Uses: <the Uses cell>` under each `/// Drill N:` line in starter and solution.
- [ ] Delete the `## Practice` section (heading, intro, table). Fix any text that points to it ("the drills above", "Practice") in "Your turn" or elsewhere.
- [ ] Replace the starter's opening comment with: "Practice drills. You write each one in the lesson text, in the box under the part that teaches it; this file is where they are saved. Keep the `/// Drill N:` lines: they mark where each drill starts. The hidden tests read this file directly, so it needs no `mod` line." Same in the solution.
- [ ] After each 4 lessons: `go test ./internal/content/` and load all lessons with `go run ./cmd/learnbox` (or the content loader test) to catch placement errors; commit `rust/learn 01-04: drills in the text` (then 05-08, 09-12).

### Task 6: Verify end to end in Docker

- [ ] Build: `(web) npm run build` in `node:lts`; `CGO_ENABLED=0 GOOS=linux go build -o learnbox-ci ./cmd/learnbox`.
- [ ] `go test ./...` → PASS.
- [ ] In `rust:slim` with a `learner` user (toolchain bin linked into `/usr/local/bin`): `learnbox verify rust/learn` → every solution passes all drills and the task, starters fail, text examples run.
- [ ] Start the service the way `scripts/ci-smoke.sh` does but in `rust:slim`, port published to localhost; run `scripts/smoke.sh` against it → all ok.
- [ ] In the browser pane, on lessons 01, 06 and 11: boxes sit under their sections; write a drill, Run → ✓; break one drill so it does not compile → its box shows the error with a visible line number, another drill still passes; Check → drill results in boxes, task in Results; edit `drills.rs` in the terminal → box reloads; Reset → boxes back to `todo!()`; a workspace made from the old starter with a renumbered lesson → `drills.rs.old` exists and boxes show the new drills; phone width (375px) → boxes readable and runnable.
- [ ] Stop and remove the container.

### Task 7: Docs, vault, ship

- [ ] README: a short "Drills" section (markers, `/// Uses:`, start-up checks, `.old` swap). Update the vault todo "Document drills and Chapter 0 in the README" (drills part done; Chapter 0 part left open).
- [ ] Vault: fix "Content model" (Lesson body conventions), "Checking a lesson" and "API surface" (Drill fields) where they now say something false; regenerate `Curriculum/` with `_tools/build_curriculum.py` from the new main; run `_tools/check_links.py`.
- [ ] Commit, rebase onto `origin/main`, push to `main` once. Tell the owner to update CT 116 with `update-lxc.sh`.
