// What the Listen player plays next. Pure, so it is tested on its own
// (listenplan.test.ts); components/listen.ts does the audio and the page.
//
// A narration is sections of chunks (internal/content/narration.go). Playing
// on goes chunk by chunk and skips Chapter 0, the glossary, unless you are
// already in it; Next and Previous move a section at a time and do stop at it.

export interface NarrChunk {
  key: string;
  chars: number;
}

export interface NarrSection {
  title: string;
  /** Index of the section's h2 among the page's h2s; -1 before the first. */
  heading: number;
  /** The section starts at the first <hr> after that h2, not at the h2. */
  after_rule?: boolean;
  chapter0?: boolean;
  chunks: NarrChunk[];
}

export interface Narration {
  available: boolean;
  reason?: string;
  voice?: string;
  sections: NarrSection[];
}

export interface Pos {
  s: number;
  c: number;
}

export function nextChunk(n: Narration, p: Pos): Pos | null {
  if (p.c + 1 < n.sections[p.s].chunks.length) return { s: p.s, c: p.c + 1 };
  for (let s = p.s + 1; s < n.sections.length; s++) {
    if (!n.sections[s].chapter0) return { s, c: 0 };
  }
  return null;
}

export function nextSection(n: Narration, p: Pos): Pos | null {
  return p.s + 1 < n.sections.length ? { s: p.s + 1, c: 0 } : null;
}

export function prevSection(_n: Narration, p: Pos): Pos {
  if (p.c > 0 || p.s === 0) return { s: p.s, c: 0 };
  return { s: p.s - 1, c: 0 };
}

/** The section to start in when the one in view is s: Chapter 0 is skipped. */
export function startSection(n: Narration, s: number): number {
  s = Math.max(0, Math.min(s, n.sections.length - 1));
  while (s < n.sections.length - 1 && n.sections[s].chapter0) s++;
  return s;
}

export function label(n: Narration, s: number, lessonTitle: string): string {
  const sec = n.sections[s];
  const name = sec.title || (sec.heading < 0 ? lessonTitle : "Introduction");
  return `Section ${s + 1} of ${n.sections.length} · ${name}`;
}

export function audioUrl(lessonId: string, p: Pos, key: string): string {
  return `/api/lessons/${lessonId}/audio/${p.s}/${p.c}?k=${encodeURIComponent(key)}`;
}
