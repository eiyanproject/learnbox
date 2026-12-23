// Finds a lesson's Chapter 0 terms in its text, for the glossary boxes
// (components/glossary.ts walks the page and draws them).
//
// A plain term matches in any case, as a whole word, with a plural -s, -es or
// (for a final y after a consonant) -ies, and the longest term wins where two start at the same
// place: "local scope" before "scope". A backticked term matches only an
// inline code span: one that is exactly it, or failing that one with the same
// name (codeKey), so `format!("{x}")` finds the term `format!(...)`. An
// inline code span that is a plain term, in any case, matches too.
//
// No imports: the tests run this under plain node.

export interface GlossTerm {
  /** The term as the table writes it, without the backticks. */
  text: string;
  /** Written in backticks in the table. */
  code: boolean;
}

export interface GlossHit {
  start: number;
  end: number;
  /** Index into GlossMatcher.terms. */
  term: number;
}

/** Everyday phrases that only look like a term. */
const IDIOMS = /\bfor\s+instance\b|\bby\s+definition\b/gi;

const WORD = /[\p{L}\p{N}_]/u;

function escape(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/** The regex source for one plain term, plural included; the caller checks the word edges. */
function pattern(term: string): string {
  let body: string;
  if (/[^\P{L}aeiou]y$/iu.test(term)) body = escape(term.slice(0, -1)) + "(?:y|ies)";
  else if (/\p{L}$/u.test(term)) body = escape(term) + "(?:e?s)?";
  else body = escape(term);
  return body.replace(/\s+/g, "\\s+");
}

/** One plain term, ready to be tried at a place in the text. */
interface Plain {
  term: number;
  re: RegExp;
  /** It starts, or ends, with a letter or digit, so no other may touch it there. */
  pre: boolean;
  post: boolean;
}

/**
 * A code term's name: a command without its options ("ls -la" is "ls"), then
 * a call or generic without its arguments ("format!(...)" is "format!",
 * "io::Result<T>" is "io::Result"). Anything else is itself.
 */
export function codeKey(s: string): string {
  let t = s.trim().replace(/;$/, "");
  const opt = /\s+--?[A-Za-z]/.exec(t);
  if (opt && opt.index > 0) t = t.slice(0, opt.index);
  const call = /^([\p{L}\p{N}_:.!@$&]+?)[(<[]/u.exec(t);
  return call ? call[1] : t;
}

export function cellTerms(terms: GlossTerm[]): GlossTerm[] {
  return terms.map((t) => ({ text: t.text.trim(), code: t.code })).filter((t) => t.text !== "");
}

/**
 * The shared terms a lesson does not explain itself. A lesson's `print(x)`
 * also covers a shared `print()`: the same name (codeKey) is the same term. So
 * does a word's plural: a lesson's "indexes" covers a shared "index".
 */
export function sharedOnly<T extends GlossTerm>(own: GlossTerm[], shared: T[]): T[] {
  const mine = new GlossMatcher(own);
  const whole = (m: GlossMatcher, s: string) => m.matchText(s).some((x) => x.start === 0 && x.end === s.length);
  return shared.filter((t) => {
    if (t.code) return mine.matchCode(t.text) < 0;
    if (whole(mine, t.text)) return false;
    const it = new GlossMatcher([t]);
    return !own.some((o) => !o.code && whole(it, o.text));
  });
}

export class GlossMatcher {
  /** The distinct terms, in table order. */
  readonly terms: GlossTerm[] = [];
  /**
   * The plain terms by first letter, longest first. One big regex would try
   * every term at every character: with a shared list, a second per lesson.
   */
  private byFirst = new Map<string, Plain[]>();
  private codeExact = new Map<string, number>();
  private codeLower = new Map<string, number>();
  private codeKeys = new Map<string, number>();

  constructor(terms: GlossTerm[]) {
    const seen = new Set<string>();
    for (const t of cellTerms(terms)) {
      const key = t.code ? "`" + t.text : t.text.toLowerCase();
      if (seen.has(key)) continue;
      seen.add(key);
      const i = this.terms.push(t) - 1;
      if (t.code) {
        this.codeExact.set(t.text, i);
        const k = codeKey(t.text);
        if (!this.codeKeys.has(k)) this.codeKeys.set(k, i);
      } else this.codeLower.set(t.text.toLowerCase(), i);
    }
    const plain = this.terms.map((t, term) => ({ ...t, term })).filter((t) => !t.code);
    for (const { text, term } of plain.sort((a, b) => b.text.length - a.text.length)) {
      const first = text[0].toLowerCase();
      if (!this.byFirst.has(first)) this.byFirst.set(first, []);
      this.byFirst.get(first)!.push({
        term,
        re: new RegExp(pattern(text), "iy"),
        pre: WORD.test(text[0]),
        post: WORD.test(text[text.length - 1]),
      });
    }
  }

  /** Every plain term in s, left to right, never overlapping. */
  matchText(s: string): GlossHit[] {
    const out: GlossHit[] = [];
    s = s.replace(IDIOMS, (x) => " ".repeat(x.length));
    for (let at = 0; at < s.length; at++) {
      const here = this.byFirst.get(s[at].toLowerCase());
      if (!here) continue;
      const inWord = at > 0 && WORD.test(s[at - 1]);
      for (const p of here) {
        if (p.pre && inWord) continue;
        p.re.lastIndex = at;
        if (!p.re.test(s)) continue;
        const end = p.re.lastIndex;
        if (p.post && end < s.length && WORD.test(s[end])) continue;
        out.push({ start: at, end, term: p.term });
        at = end - 1;
        break;
      }
    }
    return out;
  }

  /** The term an inline code span is, or -1. */
  matchCode(s: string): number {
    const t = s.trim();
    return this.codeExact.get(t) ?? this.codeLower.get(t.toLowerCase()) ?? this.codeKeys.get(codeKey(t)) ?? -1;
  }
}

/** s cut at the hits; term is -1 for the text between them. */
export function splitText(s: string, hits: GlossHit[]): { text: string; term: number }[] {
  const out: { text: string; term: number }[] = [];
  let at = 0;
  for (const x of hits) {
    if (x.start > at) out.push({ text: s.slice(at, x.start), term: -1 });
    out.push({ text: s.slice(x.start, x.end), term: x.term });
    at = x.end;
  }
  if (at < s.length) out.push({ text: s.slice(at), term: -1 });
  return out;
}
