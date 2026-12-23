# Python projects implementation plan

**Goal:** Python 3.15 for the learner, and four `watchpost` project stages.
**Spec:** `docs/superpowers/specs/2026-12-23-python-projects-design.md`.
Executed natively in one session.

## Constraints

- Standard library only. Use only what the stage's level has taught; anything
  else is given code or is explained in the gap's text.
- A gap raises `NotImplementedError("<function>() in <file>")`; `main.py`
  turns that into one line naming the gap. No gap may run at import time.
- Hidden tests replace a gap's neighbours, so each gap passes on its own.
- Wording rules as in the vault note *Writing content*.

## Tasks

- [x] 1. `scripts/install-python.sh`, called by `install.sh`. Test: clean
      Debian 13 container, existing 3.13 `.venv` with extra packages; run
      twice; run offline.
- [x] 2. `learnbox verify` for python, ccna, mindset, security and aws on
      3.15; fix failures and lines that state an old version.
- [x] 3-6. One task per stage in `content/python/projects/NN-*`: `lesson.md`,
      `starter/`, `solution/` (files with gaps only), `tests/test_watchpost.py`.
      Done when verify passes, every gap's test fails on the starter, and
      filling in any single gap alone makes exactly its own tests pass.
- [x] 7. `track.yaml` section, docs/DETAILS.md, README, vault notes; push.

## Review focus

- A learner's data files change when the program runs: whole-program tests
  use their own temporary files.
- Two profiles run a stage at once: demo services take free ports.
- CRLF or a missing final newline in a data file: parsing strips lines.
- Ctrl+C while watching or serving: exits cleanly, no traceback.
- Check on a slow box: tests assert order and overlap, not tight timings.
