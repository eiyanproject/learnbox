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

const WORD = /[\p{L}\p{N}_]/u;

function escape(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/** The regex source for one plain term. */
function pattern(term: string): string {
  let body: string;
  if (/[^\P{L}aeiou]y$/iu.test(term)) body = escape(term.slice(0, -1)) + "(?:y|ies)";
  else if (/\p{L}$/u.test(term)) body = escape(term) + "(?:e?s)?";
  else body = escape(term);
  body = body.replace(/\s+/g, "\\s+");
  const pre = WORD.test(term[0]) ? "(?<![\\p{L}\\p{N}_])" : "";
  const post = WORD.test(term[term.length - 1]) ? "(?![\\p{L}\\p{N}_])" : "";
  return pre + body + post;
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

export class GlossMatcher {
  /** The distinct terms, in table order. */
  readonly terms: GlossTerm[] = [];
  private re: RegExp | null = null;
  /** Each alternative of re, longest first, mapped back to its term. */
  private order: number[] = [];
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
    this.order = this.terms
      .map((t, i) => (t.code ? -1 : i))
      .filter((i) => i >= 0)
      .sort((a, b) => this.terms[b].text.length - this.terms[a].text.length);
    if (this.order.length) {
      this.re = new RegExp(this.order.map((i) => "(" + pattern(this.terms[i].text) + ")").join("|"), "giu");
    }
  }

  /** Every plain term in s, left to right, never overlapping. */
  matchText(s: string): GlossHit[] {
    if (!this.re) return [];
    const out: GlossHit[] = [];
    for (const m of s.matchAll(this.re)) {
      const alt = m.findIndex((g, k) => k > 0 && g !== undefined);
      out.push({ start: m.index, end: m.index + m[0].length, term: this.order[alt - 1] });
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
