import { test } from "node:test";
import assert from "node:assert/strict";
import { audioUrl, label, nextChunk, nextSection, prevSection, startSection, type Narration } from "./listenplan.ts";

const ch = (n: number) => Array.from({ length: n }, (_, i) => ({ key: `k${i}`, chars: 10 }));

// intro, What you'll learn, Chapter 0, the text after its rule, Mutex
const n: Narration = {
  available: true,
  voice: "v",
  sections: [
    { title: "", heading: -1, chunks: ch(1) },
    { title: "What you'll learn", heading: 0, chunks: ch(2) },
    { title: "Chapter 0: words", heading: 1, chapter0: true, chunks: ch(3) },
    { title: "", heading: 1, after_rule: true, chunks: ch(1) },
    { title: "Mutex", heading: 2, chunks: ch(2) },
  ],
};

test("playing on goes chunk by chunk and skips Chapter 0", () => {
  assert.deepEqual(nextChunk(n, { s: 0, c: 0 }), { s: 1, c: 0 });
  assert.deepEqual(nextChunk(n, { s: 1, c: 0 }), { s: 1, c: 1 });
  assert.deepEqual(nextChunk(n, { s: 1, c: 1 }), { s: 3, c: 0 });
  assert.deepEqual(nextChunk(n, { s: 4, c: 1 }), null);
});

test("inside Chapter 0 (chosen with Previous), playing on reads it to the end", () => {
  assert.deepEqual(nextChunk(n, { s: 2, c: 0 }), { s: 2, c: 1 });
  assert.deepEqual(nextChunk(n, { s: 2, c: 2 }), { s: 3, c: 0 });
});

test("Next and Previous move by section and do reach Chapter 0", () => {
  assert.deepEqual(nextSection(n, { s: 1, c: 1 }), { s: 2, c: 0 });
  assert.deepEqual(nextSection(n, { s: 4, c: 0 }), null);
  assert.deepEqual(prevSection(n, { s: 3, c: 0 }), { s: 2, c: 0 });
  // Partway into a section, Previous goes back to its start first.
  assert.deepEqual(prevSection(n, { s: 4, c: 1 }), { s: 4, c: 0 });
  assert.deepEqual(prevSection(n, { s: 0, c: 0 }), { s: 0, c: 0 });
});

test("starting where you are skips Chapter 0 when it is in view", () => {
  assert.equal(startSection(n, 0), 0);
  assert.equal(startSection(n, 4), 4);
  assert.equal(startSection(n, 2), 3);
  assert.equal(startSection(n, 99), 4);
  assert.equal(startSection(n, -1), 0);
});

test("labels and URLs", () => {
  assert.equal(label(n, 4, "Locks"), "Section 5 of 5 · Mutex");
  assert.equal(label(n, 0, "Locks"), "Section 1 of 5 · Locks");
  assert.equal(label(n, 3, "Locks"), "Section 4 of 5 · Introduction");
  assert.equal(audioUrl("rust/learn/locks", { s: 4, c: 1 }, "k1"), "/api/lessons/rust/learn/locks/audio/4/1?k=k1");
});
