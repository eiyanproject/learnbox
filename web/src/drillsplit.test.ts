import { test } from "node:test";
import assert from "node:assert/strict";
import { splitDrills, joinDrills, firstLine, drillsText, drillSyntax, PYTHON_DRILLS, RUST_DRILLS } from "./drillsplit.ts";

const fixture = [
  "// Practice drills.",
  "// Keep the marker lines.",
  "",
  "/// Drill 1: `one()` is `1`",
  "pub fn one() -> i32 {",
  "    todo!()",
  "}",
  "",
  "/// Drill 2: `two()` is `2`",
  "/// Uses: a literal",
  "pub fn two() -> i32 {",
  "    todo!()",
  "}",
  "",
  "/// Drill 3: `three()` is `3`",
  "pub fn three() -> i32 {",
  "    todo!()",
  "}",
  "",
].join("\n");

test("round trip", () => {
  assert.equal(joinDrills(splitDrills(fixture)), fixture);
  const crlf = fixture.replaceAll("\n", "\r\n");
  assert.equal(joinDrills(splitDrills(crlf)), crlf);
});

test("pieces", () => {
  const doc = splitDrills(fixture);
  assert.deepEqual(doc.pieces.map((p) => p.n), [1, 2, 3]);
  assert.ok(doc.pieces[2].body.startsWith("pub fn three"));
  assert.equal(doc.head, "// Practice drills.\n// Keep the marker lines.\n\n");
});

test("no uses line", () => {
  const doc = splitDrills(fixture);
  assert.equal(doc.pieces[0].comment, "/// Drill 1: `one()` is `1`\n");
  assert.equal(doc.pieces[1].comment, "/// Drill 2: `two()` is `2`\n/// Uses: a literal\n");
});

test("missing marker", () => {
  const doc = splitDrills(fixture.replace("/// Drill 2: `two()` is `2`\n", ""));
  assert.deepEqual(doc.pieces.map((p) => p.n), [1, 3]);
});

test("no markers", () => {
  const src = "fn main() {}\n";
  const doc = splitDrills(src);
  assert.equal(doc.head, src);
  assert.equal(doc.pieces.length, 0);
});

test("firstLine", () => {
  const doc = splitDrills(fixture);
  assert.equal(firstLine(doc, 1), 5);
  assert.equal(firstLine(doc, 2), 11);
  assert.equal(firstLine(doc, 9), 0);
});

test("edited body joins back", () => {
  const doc = splitDrills(fixture);
  doc.pieces[0].body = "pub fn one() -> i32 {\n    1\n}\n\n";
  assert.equal(joinDrills(doc), fixture.replace("    todo!()", "    1"));
});

test("drillsText: nothing to save before the file has loaded", () => {
  // Saving "" here would wipe the learner's drills.rs.
  assert.equal(drillsText(null, new Map([[1, "x"]])), null);
});

test("drillsText: box bodies replace their pieces", () => {
  const doc = splitDrills(fixture);
  const out = drillsText(doc, new Map([[2, "pub fn two() -> i32 {\n    2\n}\n\n"]]));
  assert.equal(out, fixture.replace("pub fn two() -> i32 {\n    todo!()", "pub fn two() -> i32 {\n    2"));
});

const pyFixture = [
  "# Practice drills.",
  "# Keep the marker lines.",
  "",
  "import math",
  "",
  "",
  "# Drill 1: `one()` returns `1`",
  "def one():",
  "    ...",
  "",
  "",
  "# Drill 2: `two()` returns `2`",
  "# Uses: a literal",
  "def two():",
  "    # an ordinary comment stays in the body",
  "    ...",
  "",
].join("\n");

test("python: round trip and pieces", () => {
  const doc = splitDrills(pyFixture, PYTHON_DRILLS);
  assert.equal(joinDrills(doc), pyFixture);
  assert.deepEqual(doc.pieces.map((p) => p.n), [1, 2]);
  assert.ok(doc.head.includes("import math"));
  assert.equal(doc.pieces[1].comment, "# Drill 2: `two()` returns `2`\n# Uses: a literal\n");
  assert.ok(doc.pieces[1].body.includes("# an ordinary comment"));
  assert.equal(firstLine(doc, 2), 14);
});

test("python: the syntax follows the file name", () => {
  assert.equal(drillSyntax("drills.py"), PYTHON_DRILLS);
  assert.equal(drillSyntax("src/drills.rs"), RUST_DRILLS);
});
