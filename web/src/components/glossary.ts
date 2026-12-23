// Glossary boxes, the same in every track: each mention of a known term in a
// lesson's text shows the term's meaning in a small box. Hover or keyboard focus shows it; a
// click, tap, Enter or Space keeps it open until the next tap elsewhere or
// Esc. Screen readers get the meaning as the term's description, from a
// hidden copy, so the visible box is aria-hidden.
//
// Terms come from two places: the lesson's own Chapter 0, and the track's
// shared list (content/<lang>/words.md). Chapter 0 wins when both explain a
// term. They are read from the tables under the "Chapter 0" heading: the bold text of
// each row's first cell (a backticked one is code), or, in a row with no bold,
// each code span in it (the "names" and "commands" tables). That section
// itself gets no boxes, and it is folded into a <details>, closed, so the
// lesson text starts at once. Code blocks, headings and drill editors get no
// boxes; an inline code span gets one when it is a term, and so does a link
// whose whole text is a term. A link still opens: on a click or Enter, or on
// the second tap of a touch screen, where the first tap shows the meaning. Matching rules are in
// glossmatch.ts.

import { GlossMatcher, sharedOnly, type GlossTerm } from "../glossmatch";

let nextId = 0;

const isLink = (el: Element) => el.tagName === "A";

/** The open box, page-wide: one at a time. */
const page: { open: Glossary | null } = { open: null };
let listening = false;

const SKIP = new Set(["PRE", "H1", "H2", "H3", "H4", "H5", "H6", "BUTTON", "SCRIPT", "STYLE", "TEXTAREA", "INPUT", "SELECT"]);

interface Entry extends GlossTerm {
  meaning: Element;
}

/**
 * The Chapter 0 heading and every block after it up to the next h2, or up to
 * a rule: lessons end Chapter 0 with "---" and go on with their introduction,
 * which must stay outside the fold.
 */
function chapterZero(root: HTMLElement): Element[] {
  const head = [...root.querySelectorAll("h2")].find((el) => /^\s*Chapter 0\b/i.test(el.textContent ?? ""));
  if (!head) return [];
  const out: Element[] = [head];
  for (let el = head.nextElementSibling; el && el.tagName !== "H2" && el.tagName !== "HR"; el = el.nextElementSibling) out.push(el);
  return out;
}

function entries(section: Element[]): Entry[] {
  const out: Entry[] = [];
  const seen = new Set<string>();
  for (const block of section) {
    const rows = block.tagName === "TABLE" ? block.querySelectorAll("tbody tr") : [];
    for (const row of rows) {
      const [termCell, meaning] = row.querySelectorAll("td");
      if (!termCell || !meaning) continue;
      const bold = [...termCell.querySelectorAll("strong")];
      const codes = [...termCell.querySelectorAll("code")];
      const terms: GlossTerm[] = bold.length
        ? bold.map((b) => {
            const code = b.querySelector("code");
            const text = (b.textContent ?? "").trim();
            return { text, code: !!code && (code.textContent ?? "").trim() === text };
          })
        : codes.length
          ? codes.map((c) => ({ text: (c.textContent ?? "").trim(), code: true }))
          : [{ text: (termCell.textContent ?? "").trim(), code: false }];
      for (const t of terms) {
        if (!t.text) continue;
        const key = t.code ? "`" + t.text : t.text.toLowerCase();
        if (seen.has(key)) continue;
        seen.add(key);
        out.push({ ...t, meaning });
      }
    }
  }
  return out;
}

/**
 * Adds the boxes to a rendered lesson or quiz notes and returns it. wordsHTML
 * is the track's shared word list; only the lesson's own words are counted on
 * the Chapter 0 fold.
 */
export function addGlossary<T extends HTMLElement>(root: T, wordsHTML = ""): T {
  const section = chapterZero(root);
  const own = entries(section);
  const list = [...own, ...sharedOnly(own, entries(tables(wordsHTML)))];
  if (list.length) new Glossary(root, new Set(section), list);
  if (section.length) fold(section, own.length);
  return root;
}

/** The tables of a shared word list; they stay out of the page. */
function tables(wordsHTML: string): Element[] {
  if (!wordsHTML) return [];
  const t = document.createElement("template");
  t.innerHTML = wordsHTML;
  return [...t.content.querySelectorAll("table")];
}

/** Puts Chapter 0 in a closed <details> whose summary is its heading. */
function fold(section: Element[], words: number) {
  const [head, ...rest] = section;
  const details = document.createElement("details");
  details.className = "chapter0";
  const summary = document.createElement("summary");
  const chevron = document.createElement("span");
  chevron.className = "ch0-chevron";
  chevron.setAttribute("aria-hidden", "true");
  const count = document.createElement("span");
  count.className = "ch0-count";
  if (words) count.textContent = `${words} terms`;
  head.before(details);
  summary.append(head, count, chevron);
  details.append(summary, ...rest);
}

class Glossary {
  private matcher: GlossMatcher;
  private descIds: string[] = [];
  private descs: HTMLElement;
  private box: HTMLElement;
  private shown: HTMLElement | null = null;
  private pinned = false;
  /** The last press was a touch, and on which link the box was already open then. */
  private touch = false;
  private armed: HTMLElement | null = null;

  constructor(
    readonly root: HTMLElement,
    skip: Set<Element>,
    private list: Entry[],
  ) {
    this.matcher = new GlossMatcher(list);
    this.descs = document.createElement("div");
    this.descs.className = "gloss-descs";
    this.descs.hidden = true;
    this.box = document.createElement("div");
    this.box.className = "gloss-box";
    this.box.setAttribute("aria-hidden", "true");
    this.box.hidden = true;

    const texts: Text[] = [];
    const codes: HTMLElement[] = [];
    const links: HTMLElement[] = [];
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        if (n.nodeType === Node.TEXT_NODE) return NodeFilter.FILTER_ACCEPT;
        const el = n as HTMLElement;
        if (skip.has(el) || SKIP.has(el.tagName) || el.isContentEditable) return NodeFilter.FILTER_REJECT;
        if (el.classList.contains("drill-slot") || el.classList.contains("gloss")) return NodeFilter.FILTER_REJECT;
        if (el.tagName === "A") {
          links.push(el);
          return NodeFilter.FILTER_REJECT;
        }
        if (el.tagName === "CODE") {
          codes.push(el);
          return NodeFilter.FILTER_REJECT;
        }
        return NodeFilter.FILTER_SKIP;
      },
    });
    for (let n = walker.nextNode(); n; n = walker.nextNode()) if (n.nodeType === Node.TEXT_NODE) texts.push(n as Text);

    for (const code of codes) {
      const i = this.matcher.matchCode(code.textContent ?? "");
      if (i < 0) continue;
      const t = this.trigger(i);
      code.replaceWith(t);
      t.append(code);
    }
    for (const link of links) {
      const i = this.linkTerm(link);
      if (i >= 0) this.mark(link, i);
    }
    for (const node of texts) {
      const s = node.data;
      const hits = this.matcher.matchText(s);
      if (!hits.length) continue;
      const frag = document.createDocumentFragment();
      let at = 0;
      for (const x of hits) {
        if (x.start > at) frag.append(s.slice(at, x.start));
        const t = this.trigger(x.term);
        t.textContent = s.slice(x.start, x.end);
        frag.append(t);
        at = x.end;
      }
      if (at < s.length) frag.append(s.slice(at));
      node.replaceWith(frag);
    }
    root.append(this.descs, this.box);

    root.addEventListener("mouseover", (e) => {
      const t = this.target(e);
      if (t && !this.pinned) this.show(t);
    });
    root.addEventListener("mouseout", (e) => {
      const t = this.target(e);
      const to = (e as MouseEvent).relatedTarget as Node | null;
      if (t && !this.pinned && !(to && (t.contains(to) || this.box.contains(to)))) this.hide();
    });
    this.box.addEventListener("mouseleave", (e) => {
      const to = e.relatedTarget as Node | null;
      if (!this.pinned && !(to && this.shown?.contains(to))) this.hide();
    });
    root.addEventListener("focusin", (e) => {
      const t = this.target(e);
      if (t && t !== this.shown) {
        this.pinned = false;
        this.show(t);
      }
    });
    root.addEventListener("focusout", (e) => {
      if (this.target(e) && !this.pinned) this.hide();
    });
    root.addEventListener("click", (e) => {
      const t = this.target(e);
      if (!t) return;
      if (!isLink(t)) this.toggle(t);
      else if (this.touch && this.armed !== t) {
        e.preventDefault();
        this.show(t);
        this.pinned = true;
      }
    });
    root.addEventListener("pointerdown", (e) => {
      this.touch = e.pointerType === "touch";
      this.armed = this.shown;
    });
    root.addEventListener("keydown", (e) => {
      const t = this.target(e);
      if (t && !isLink(t) && (e.key === "Enter" || e.key === " ")) {
        e.preventDefault();
        this.toggle(t);
      }
    });
    listen();
  }

  private target(e: Event): HTMLElement | null {
    const el = e.target instanceof Element ? e.target.closest<HTMLElement>(".gloss") : null;
    return el && this.root.contains(el) ? el : null;
  }

  /** The term a link's whole text is, or -1. */
  private linkTerm(a: HTMLElement): number {
    const s = (a.textContent ?? "").trim();
    const only = a.children.length === 1 ? a.children[0] : null;
    if (only?.tagName === "CODE" && (only.textContent ?? "").trim() === s) return this.matcher.matchCode(s);
    const hit = this.matcher.matchText(s)[0];
    return hit && hit.start === 0 && hit.end === s.length ? hit.term : -1;
  }

  /** The element for one mention of term i. */
  private trigger(i: number): HTMLElement {
    const t = document.createElement("span");
    t.tabIndex = 0;
    t.setAttribute("role", "button");
    this.mark(t, i);
    return t;
  }

  /** Makes t show the meaning of term i. */
  private mark(t: HTMLElement, i: number) {
    if (!this.descIds[i]) {
      const id = `gloss-${++nextId}`;
      const d = document.createElement("span");
      d.id = id;
      d.append(...[...this.list[i].meaning.childNodes].map((c) => c.cloneNode(true)));
      this.descs.append(d);
      this.descIds[i] = id;
    }
    t.classList.add("gloss");
    t.setAttribute("aria-describedby", this.descIds[i]);
    t.dataset.term = String(i);
  }

  private toggle(t: HTMLElement) {
    if (this.pinned && this.shown === t) {
      this.hide();
    } else {
      this.show(t);
      this.pinned = true;
    }
  }

  show(t: HTMLElement) {
    if (page.open && page.open !== this) page.open.hide();
    page.open = this;
    const entry = this.list[Number(t.dataset.term)];
    const name = document.createElement("div");
    name.className = "gloss-term";
    if (entry.code) {
      const c = document.createElement("code");
      c.textContent = entry.text;
      name.append(c);
    } else {
      name.textContent = entry.text;
    }
    const mean = document.createElement("div");
    mean.className = "gloss-mean";
    mean.append(...[...entry.meaning.childNodes].map((c) => c.cloneNode(true)));
    this.box.replaceChildren(name, mean);
    if (this.shown) delete this.shown.dataset.open;
    this.shown = t;
    this.pinned = false;
    t.dataset.open = "";
    this.box.hidden = false;
    this.place();
  }

  hide() {
    if (this.shown) delete this.shown.dataset.open;
    this.shown = null;
    this.pinned = false;
    this.box.hidden = true;
    if (page.open === this) page.open = null;
  }

  /** Under the term, or over it when there is no room under; inside the window. Closes once the term is out of sight. */
  place() {
    const t = this.shown;
    if (!t) return;
    const r = t.getClientRects()[0] ?? t.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) {
      this.hide(); // scrolled out of sight: a box left floating would point at nothing
      return;
    }
    const b = this.box;
    const gap = 6,
      edge = 8;
    const w = b.offsetWidth,
      hgt = b.offsetHeight;
    const left = Math.max(edge, Math.min(r.left, innerWidth - w - edge));
    let top = r.bottom + gap;
    if (top + hgt > innerHeight - edge && r.top - gap - hgt >= edge) top = r.top - gap - hgt;
    b.style.left = `${left}px`;
    b.style.top = `${top}px`;
  }

  /** Whether an event happened on the open term or its box. */
  owns(target: EventTarget | null): boolean {
    return target instanceof Node && (!!this.shown?.contains(target) || this.box.contains(target));
  }
}

/** Page-wide listeners, added once: tap elsewhere or Esc closes; scrolling moves the box. */
function listen() {
  if (listening) return;
  listening = true;
  document.addEventListener("pointerdown", (e) => {
    if (page.open && !page.open.owns(e.target)) page.open.hide();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && page.open) page.open.hide();
  });
  const follow = () => {
    if (!page.open) return;
    if (!page.open.root.isConnected) page.open.hide();
    else page.open.place();
  };
  document.addEventListener("scroll", follow, { capture: true, passive: true });
  window.addEventListener("resize", follow);
}
