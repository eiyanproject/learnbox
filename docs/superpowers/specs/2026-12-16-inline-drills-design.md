# Inline drills — design

Date: 2026-12-16. Branch `inline-drills`, from main `ac54279`.

## Why

The Rust Beginner lessons teach several ideas, then ask for about 10 practice
drills all at once: a "Practice" table at the end of the text, the code in a
separate `src/drills.rs` tab in the side editor, and the Run buttons in a list
under the Results tab. The owner found this distracting and could not tell
which drill belonged to which idea. Each drill should sit directly under the
part of the text that teaches it, so reading, writing and running happen in
one place.

## Goals

- Each drill appears inside the lesson text, right after the section it
  practises: the task, a small code editor holding only that drill's
  function, a **Run** button, and the result underneath.
- The lesson reads top to bottom: a section, its drills, the next section,
  its drills, … then "Your turn".
- "Your turn" (the main task) stays as it is: side editor with `lib.rs` /
  `main.rs`, terminal, Results, **Check**.

## Non-goals

- Drills for tracks that have none (Python, Java, C, …). Only the 12 Rust
  Beginner lessons (`content/rust/learn/01…12`) have drills today.
- Changing what any drill asks or how it is graded.
- Changing XP, attempts or progress: a drill Run still earns nothing and
  counts no attempt.

## Anti-goals (a failure even if it works)

- The same drill shown in two places (text and side tab, or text and Results
  list): that is the distraction this removes.
- A drill box that lets the learner break the file so other drills stop
  running.
- Losing what the learner already wrote in `src/drills.rs`.

## Constraints found in the code

- `src/drills.rs` is one file, cut into drills by `/// Drill N:` lines
  (`internal/runner/drills.go`). The runner already builds and tests one
  drill alone (`POST /api/lessons/{id}/drills/{n}`), and Check runs all of
  them first.
- The workspace only reads and writes files listed in the lesson's `files:`
  (`internal/workspace/workspace.go`), so `src/drills.rs` must stay in that
  list even though it gets no side tab.
- Markdown is rendered server-side with raw HTML disabled
  (`internal/content/markdown.go`), so a drill's place in the text needs a
  marker that is not HTML.
- Bad content is a start-up failure, not a runtime one (house rule).
- `learnbox verify` runs code blocks in lesson text (`lib/prose`); a marker
  must not look like a runnable block to it.
- Below 860px the lesson page shows one pane at a time; drill boxes live in
  the lesson pane, so they work there unchanged.

## Approaches considered

1. **Small editor inside the text** — picked by the owner. Read, type and run
   in one spot. Costs a second kind of editor on the page.
2. **Drill card in the text, typing in the side editor** — the card has Run
   and the result; clicking it jumps the side editor to the function. Less to
   build, but the eyes still move between text and editor, which is the
   problem being solved.
3. **One file per drill** (`src/drill_04.rs` …) — clean storage, but needs
   runner, test, reset and starter changes in every lesson, and moves
   learners' existing work. Rejected: `drills.rs` with its markers already
   gives each drill its own piece.

## Design

### Content: where each drill goes

- A marker line on its own in `lesson.md` places drills: `::drill 4` (or
  `::drill 4 5 6` for several in a row). It goes after the paragraph that
  teaches what the drill uses — the "Uses" column of each lesson's current
  Practice table says which section that is.
- The server turns each marker into an empty placeholder in the rendered
  HTML (`<div class="drill-slot" data-n="4">`), with a goldmark AST step, so
  raw HTML stays off.
- Lesson load fails (start-up error) if a marker names a drill the lesson
  does not have, or a drill has no marker, or a drill is placed twice.
- Drills are renumbered so numbers rise through the text, wherever a
  section's drills would otherwise appear out of order. Renumbering touches
  the starter, the solution and `tests/drills.rs` of that lesson together.
- The "Practice" heading, its intro and its table are removed. Each box
  shows the task line (the `/// Drill N:` text) and the "Uses" note, which
  moves into the drill's comment in the starter as a second `///` line so it
  has one home.
- `src/drills.rs` stays in `files:`. Its opening comment is reworded: drills
  are written in the lesson text.

### Page: the drill box

Shown in place of each placeholder:

```
┌ Drill 4 ─────────────────────────────── ▷ Run ┐
│ shout("hi") is "hi!"          uses format!     │
│ ┌─────────────────────────────────────────────┐ │
│ │ pub fn shout(word: &str) -> String {        │ │
│ │     todo!()                                 │ │
│ │ }                                           │ │
│ └─────────────────────────────────────────────┘ │
│ ✓ passed          (or the failing test / compiler error) │
└──────────────────────────────────────────────────┘
```

- The editor is the same CodeMirror setup as the side editor (theme, Rust
  highlighting, Tab indents), sized to its content, no line numbers needed.
- It holds only the drill's body: the lines after its `/// Drill N:` /
  `///` comment up to the next drill. The marker lines are not editable, so
  the learner cannot break the cut.
- The page loads `src/drills.rs` once, splits it the same way the runner
  does (shared top lines + one piece per drill), and on any box change joins
  the pieces back and saves the whole file through the existing save path
  (debounced, mtime-checked, same "saved" state).
- **Run** saves first, then calls the existing drill endpoint; only that
  box's result changes. Ctrl+Enter inside a box runs that drill.
- **Check** (side panel) still runs every drill then the task; each drill's
  result lands in its own box, the Results tab shows only the task's tests.
- **Reset** (side panel) restores starter files as today; the boxes reload.
- If `src/drills.rs` changes on disk from the terminal, the boxes reload the
  same way the side editor picks up outside changes.
- Side editor: no `src/drills.rs` tab when the lesson has drills. Results
  tab: the Practice list and its intro go away.

### Docs and vault

- README gains a short "Drills" section (closes the vault todo "Document
  drills and Chapter 0 in the README").
- Vault notes made wrong by this are fixed in the same pass: Content model,
  Checking a lesson, API surface (if the endpoint text changes), and the
  Curriculum notes are regenerated from the new main.

## Verification

- Go tests for the marker step (placement, unknown drill, missing drill,
  duplicate) and for the split/join of `drills.rs` if it moves server-side.
- `learnbox verify rust/learn` passes: reference solutions pass every drill
  and the task, starters fail, lesson text examples still run.
- In a local Docker dev copy: open all 12 lessons, write and run a drill in a
  box, break one drill and see the others still run, Check, Reset, terminal
  edit reloads the box, phone width.
- Then push to main and the owner updates CT 116.

## Left to the builder

- Exact styling of the box (follow the app's existing `.test.drill` and
  card styles).
- Whether split/join lives in the frontend only or is shared with Go.
- Which section each drill attaches to, from the "Uses" column; where it is
  unclear, after the section that introduces the newest thing it uses.
