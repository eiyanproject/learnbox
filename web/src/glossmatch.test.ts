import { test } from "node:test";
import assert from "node:assert/strict";
import { GlossMatcher, cellTerms, codeKey, sharedOnly, splitText } from "./glossmatch.ts";

const m = new GlossMatcher([
  { text: "scope", code: false },
  { text: "local scope", code: false },
  { text: "dictionary", code: false },
  { text: "box", code: false },
  { text: "C++", code: false },
  { text: "--help", code: false },
  { text: "io::Result<T>", code: true },
  { text: "Scope", code: false }, // a repeat of "scope": the first one wins
  { text: "", code: false }, // ignored
]);

/** The matched text of each hit, with the term it found. */
function hits(s: string): [string, string][] {
  return m.matchText(s).map((x) => [s.slice(x.start, x.end), m.terms[x.term].text]);
}

test("the longest term wins at a position", () => {
  assert.deepEqual(hits("a local scope and a scope"), [
    ["local scope", "local scope"],
    ["scope", "scope"],
  ]);
});

test("whole words only", () => {
  assert.deepEqual(hits("telescope scoped boxer inbox"), []);
});

test("any case", () => {
  assert.deepEqual(hits("Scope. SCOPE"), [
    ["Scope", "scope"],
    ["SCOPE", "scope"],
  ]);
});

test("plurals", () => {
  assert.deepEqual(hits("scopes, boxes, dictionaries"), [
    ["scopes", "scope"],
    ["boxes", "box"],
    ["dictionaries", "dictionary"],
  ]);
});

test("plurals of a vowel and y take -s", () => {
  const k = new GlossMatcher([{ text: "key", code: false }, { text: "array", code: false }]);
  assert.deepEqual(
    k.matchText("Keys, arrays, a key").map((x) => [x.start, x.end]),
    [[0, 4], [6, 12], [16, 19]],
  );
});

test("a phrase matches across a line break", () => {
  assert.deepEqual(hits("the local\nscope"), [["local\nscope", "local scope"]]);
});

test("terms that start or end with punctuation", () => {
  assert.deepEqual(hits("C++ and --help, not C++x"), [
    ["C++", "C++"],
    ["--help", "--help"],
    ["C++", "C++"],
  ]);
});

test("backticked terms never match plain text", () => {
  assert.deepEqual(hits("io::Result<T> here"), []);
});

test("letters outside ASCII are word characters", () => {
  assert.deepEqual(hits("scopeé éscope"), []);
});

test("inline code matches a whole term", () => {
  const code = (s: string) => {
    const i = m.matchCode(s);
    return i < 0 ? null : m.terms[i].text;
  };
  assert.equal(code("io::Result<T>"), "io::Result<T>");
  assert.equal(code("io::result<t>"), null); // backticked: exact
  assert.equal(code("io::Result<String>"), "io::Result<T>"); // same name
  assert.equal(code("Local Scope"), "local scope"); // plain: any case
  assert.equal(code(" scope "), "scope");
  assert.equal(code("scope.x"), null);
});

test("no terms, no hits", () => {
  const empty = new GlossMatcher([]);
  assert.deepEqual(empty.matchText("anything"), []);
  assert.equal(empty.matchCode("anything"), -1);
});

test("splitText keeps every character", () => {
  const s = "a local scope, and boxes.";
  const parts = splitText(s, m.matchText(s));
  assert.equal(parts.map((p) => p.text).join(""), s);
  assert.deepEqual(
    parts.map((p) => [p.text, p.term]),
    [
      ["a ", -1],
      ["local scope", 1],
      [", and ", -1],
      ["boxes", 3],
      [".", -1],
    ],
  );
});

test("cellTerms trims and drops blanks", () => {
  assert.deepEqual(cellTerms([{ text: " artifact bucket ", code: false }, { text: " ", code: false }]), [
    { text: "artifact bucket", code: false },
  ]);
});

test("codeKey is a code term's name", () => {
  assert.equal(codeKey("format!(...)"), "format!");
  assert.equal(codeKey('format!("move {x},{y}")'), "format!");
  assert.equal(codeKey("format!"), "format!");
  assert.equal(codeKey("io::Result<T>"), "io::Result");
  assert.equal(codeKey("h.join().unwrap()"), "h.join");
  assert.equal(codeKey("ls -la"), "ls");
  assert.equal(codeKey("aws codepipeline get-pipeline --name N"), "aws codepipeline get-pipeline");
  assert.equal(codeKey("use std::thread;"), "use std::thread");
  assert.equal(codeKey("v * 2"), "v * 2");
  assert.equal(codeKey("a - b"), "a - b");
  assert.equal(codeKey("[1, 2]"), "[1, 2]");
});

test("inline code matches a code term by its name", () => {
  const cm = new GlossMatcher([
    { text: "format!(...)", code: true },
    { text: "h.join().unwrap()", code: true },
    { text: "h.join().is_err()", code: true },
    { text: "aws s3 ls --recursive", code: true },
  ]);
  const code = (s: string) => {
    const i = cm.matchCode(s);
    return i < 0 ? null : cm.terms[i].text;
  };
  assert.equal(code("format!"), "format!(...)");
  assert.equal(code('format!("{x}")'), "format!(...)");
  assert.equal(code("Format!"), null); // code keeps its case
  assert.equal(code("h.join().is_err()"), "h.join().is_err()"); // exact first
  assert.equal(code("h.join()"), "h.join().unwrap()"); // then the first by name
  assert.equal(code("aws s3 ls"), "aws s3 ls --recursive");
  assert.equal(code("formatted"), null);
});

test("a lesson's own term wins over the shared one", () => {
  const plain = (text: string) => ({ text, code: false });
  const code = (text: string) => ({ text, code: true });
  const own = [plain("Lock"), plain("indexes"), code("print(x)")];
  const shared = [plain("lock"), plain("index"), plain("spin lock"), plain("thread"), code("print()"), code("len()")];
  assert.deepEqual(
    sharedOnly(own, shared).map((t) => t.text),
    ["spin lock", "thread", "len()"],
  );
});

test("everyday phrases get no hint", () => {
  const m = new GlossMatcher([{ text: "instance", code: false }]);
  assert.deepEqual(m.matchText("For instance, an instance of A."), [{ start: 17, end: 25, term: 0 }]);
});
