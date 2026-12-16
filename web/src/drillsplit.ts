// Cuts a lesson's drill file (src/drills.rs or drills.py) into one piece per
// drill, the same way the runner does (internal/runner/drills.go):
// everything before the first "Drill N:" line is shared, and each drill runs
// from its marker to the next. A piece's comment is its marker plus the
// comment lines right after it (the "Uses:" line); its body is the rest,
// which the page lets the learner edit. joinDrills(splitDrills(x)) === x for
// any x.
//
// No imports: the tests run this under plain node.

export interface DrillPiece {
  n: number;
  comment: string;
  body: string;
}

export interface DrillDoc {
  head: string;
  pieces: DrillPiece[];
}

/** How one language marks its drills. */
export interface DrillSyntax {
  /** The "Drill N:" line that starts a drill. */
  marker: RegExp;
  /** A comment line after it that belongs to the drill's heading. */
  docLine: RegExp;
  /** The file's opening comment lines, which are not shown as shared code. */
  intro: RegExp;
}

export const RUST_DRILLS: DrillSyntax = {
  marker: /^\s*\/\/\/\s*Drill (\d+):/,
  docLine: /^\s*\/\/\//,
  intro: /^(\/\/.*\r?\n)*/,
};

// Python takes only the "# Uses:" line into the heading: an ordinary comment
// at the top of a drill's body stays in the editor.
export const PYTHON_DRILLS: DrillSyntax = {
  marker: /^\s*#\s*Drill (\d+):/,
  docLine: /^\s*#\s*Uses:/,
  intro: /^(#.*\r?\n)*/,
};

/** The syntax for a drill file, by its name. */
export function drillSyntax(file: string): DrillSyntax {
  return file.endsWith(".py") ? PYTHON_DRILLS : RUST_DRILLS;
}

/** Lines with their line endings kept. */
function lines(src: string): string[] {
  return src.match(/[^\n]*\n|[^\n]+$/g) ?? [];
}

export function splitDrills(src: string, syn: DrillSyntax = RUST_DRILLS): DrillDoc {
  const doc: DrillDoc = { head: "", pieces: [] };
  let cur: DrillPiece | null = null;
  let inComment = false;
  for (const line of lines(src)) {
    const m = syn.marker.exec(line);
    if (m) {
      cur = { n: Number(m[1]), comment: line, body: "" };
      doc.pieces.push(cur);
      inComment = true;
    } else if (!cur) {
      doc.head += line;
    } else if (inComment && syn.docLine.test(line)) {
      cur.comment += line;
    } else {
      inComment = false;
      cur.body += line;
    }
  }
  return doc;
}

export function joinDrills(doc: DrillDoc): string {
  return doc.head + doc.pieces.map((p) => p.comment + p.body).join("");
}

/** The 1-based line of the drill file where drill n's body starts; 0 if it has none. */
export function firstLine(doc: DrillDoc, n: number): number {
  const count = (s: string) => lines(s).length;
  let line = count(doc.head) + 1;
  for (const p of doc.pieces) {
    line += count(p.comment);
    if (p.n === n) return line;
    line += count(p.body);
  }
  return 0;
}

/**
 * The file to save: doc with each piece in bodies replaced by that body.
 * null when the file has not loaded (doc is null): there is nothing to save,
 * and saving "" would wipe it.
 */
export function drillsText(doc: DrillDoc | null, bodies: Map<number, string>): string | null {
  if (!doc) return null;
  return joinDrills({ head: doc.head, pieces: doc.pieces.map((p) => ({ ...p, body: bodies.get(p.n) ?? p.body })) });
}
