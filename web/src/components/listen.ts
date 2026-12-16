// The Listen player: reads the lesson aloud, section by section, so it can be
// followed with the screen off or from across the room.
//
// The server renders each chunk of a few sentences once and caches it
// (internal/tts); this plays them one after another in an <audio> element, so
// it keeps going with the screen locked, and the lock screen and headphone
// buttons work through the Media Session API. Every action is a button in the
// bar; Space and the arrow keys are only shortcuts while the bar has focus.
//
// A quiet lo-fi loop can play underneath ("Beat"). It is its own looping
// <audio>, not mixed into the speech, so the cached speech stays clean. The
// file is made quiet in itself (-34 LUFS against the voice's -16): iPhones
// ignore volume set by a page.

import { api, ApiError } from "../api";
import { h, icon } from "../dom";
import { icons } from "../icons";
import { audioUrl, label, nextChunk, nextSection, prevSection, startSection, type Narration, type Pos } from "../listenplan";
import { store, stored } from "../theme";

const RATES = [0.75, 1, 1.25, 1.5];
const BED = "/listen/lofi-bed.opus";

export interface ListenOpts {
  lessonId: string;
  title: string;
  trackTitle: string;
  /** The rendered lesson text: sections are found and highlighted in it. */
  article: HTMLElement;
  /** What scrolls the article; null for the window. */
  scroller: HTMLElement | null;
}

export class Listener {
  readonly button: HTMLButtonElement;
  readonly bar: HTMLElement;

  private narr: Narration | null = null;
  private pos: Pos | null = null;
  private wanted = false; // the user pressed play
  private switching = false; // a new src is loading: its "pause" event is not the user's
  private lit: Element[] = [];
  private voice = new Audio();
  private bed = new Audio();
  private rate = stored<number>("listen.rate", 1);
  private beat = stored<boolean>("listen.beat", true);

  private playBtn: HTMLButtonElement;
  private prevBtn: HTMLButtonElement;
  private nextBtn: HTMLButtonElement;
  private rateBtn: HTMLButtonElement;
  private beatBtn: HTMLButtonElement;
  private secEl: HTMLElement;
  private statusEl: HTMLElement;

  constructor(private o: ListenOpts) {
    this.button = h(
      "button",
      { class: "btn ghost listen-btn", type: "button", title: "Read this lesson aloud", "aria-expanded": "false", "aria-controls": "listen-bar", onclick: () => void this.toggleOpen() },
      icon(icons.headphones),
      "Listen",
    );
    const btn = (cls: string, title: string, glyph: string, on: () => void, text?: string) =>
      h("button", { class: `lsbtn ${cls}`, type: "button", title, "aria-label": title, onclick: on }, icon(glyph), text ? h("span", null, text) : null);
    this.prevBtn = btn("", "Previous section", icons.skipBack, () => this.go(this.pos && this.narr ? prevSection(this.narr, this.pos) : null));
    this.playBtn = btn("main", "Play", icons.play, () => (this.wanted ? this.pause() : void this.play()));
    this.nextBtn = btn("", "Next section", icons.skipFwd, () => this.go(this.pos && this.narr ? nextSection(this.narr, this.pos) : null));
    this.rateBtn = h("button", { class: "lsbtn rate", type: "button", title: "Reading speed", onclick: () => this.cycleRate() });
    this.beatBtn = btn("beat", "Background beat", icons.music, () => this.toggleBeat(), "Beat");
    const closeBtn = btn("", "Close the player", icons.close, () => this.close());
    this.secEl = h("div", { class: "ls-sec" });
    this.statusEl = h("div", { class: "ls-status", "aria-live": "polite" });
    this.bar = h(
      "section",
      { class: "listen", id: "listen-bar", role: "region", "aria-label": "Listen", tabindex: "0", hidden: true, onkeydown: (e: Event) => this.key(e as KeyboardEvent) },
      h("div", { class: "ls-ctrl" }, this.prevBtn, this.playBtn, this.nextBtn),
      h("div", { class: "ls-info" }, this.secEl, this.statusEl),
      h("div", { class: "ls-opts" }, this.rateBtn, this.beatBtn, closeBtn),
    );
    this.paintRate();
    this.paintBeat();
    this.paintPlay();

    this.voice.preload = "auto";
    this.bed.loop = true;
    this.bed.preload = "none";
    this.voice.addEventListener("loadstart", () => (this.switching = false));
    this.voice.addEventListener("waiting", () => this.wanted && this.status("Preparing the audio…"));
    this.voice.addEventListener("playing", () => {
      this.status("");
      this.syncBed();
    });
    this.voice.addEventListener("ended", () => this.ended());
    this.voice.addEventListener("error", () => void this.failed());
    // Paused from outside: headphones unplugged, another app took the audio.
    this.voice.addEventListener("pause", () => {
      if (this.switching || this.voice.ended || !this.wanted) return;
      this.wanted = false;
      this.syncBed();
      this.paintPlay();
    });
  }

  // ---------- opening and loading ----------

  private async toggleOpen() {
    if (!this.bar.hidden) {
      if (!this.narr?.available) return;
      if (this.wanted) this.pause();
      else void this.play();
      return;
    }
    this.bar.hidden = false;
    this.button.setAttribute("aria-expanded", "true");
    this.bar.focus({ preventScroll: true });
    if (await this.load()) void this.play();
  }

  private async load(): Promise<boolean> {
    if (this.narr) return this.narr.available;
    this.secEl.textContent = this.o.title;
    this.status("Loading…");
    try {
      this.narr = await api.narration(this.o.lessonId);
    } catch (e) {
      this.status(e instanceof ApiError ? e.message : "Could not load this lesson for listening.", true);
      return false;
    }
    if (!this.narr.available || this.narr.sections.length === 0) {
      this.status(this.narr.reason || "This lesson has nothing to read aloud.", true);
      for (const b of [this.prevBtn, this.playBtn, this.nextBtn, this.rateBtn, this.beatBtn]) b.disabled = true;
      return false;
    }
    this.status("");
    this.setupMediaSession();
    return true;
  }

  // ---------- playing ----------

  private async play() {
    if (!(await this.load()) || !this.narr) return;
    if (!this.pos) this.pos = { s: startSection(this.narr, this.inView()), c: 0 };
    this.wanted = true;
    if (!this.voice.src || this.voice.dataset.pos !== `${this.pos.s}/${this.pos.c}`) this.cue(this.pos);
    this.start();
    this.paintPlay();
  }

  private pause() {
    this.wanted = false;
    this.voice.pause();
    this.syncBed();
    this.paintPlay();
  }

  private start() {
    this.voice.playbackRate = this.rate;
    this.voice.play().catch((e: unknown) => {
      // A source error is reported by the "error" event; this is the rest,
      // such as a browser that wants a tap first.
      if (e instanceof DOMException && e.name === "NotAllowedError") {
        this.wanted = false;
        this.paintPlay();
        this.status("Press play to start.");
      }
    });
    this.syncBed();
  }

  /** Points the voice at chunk p (and highlights its section). */
  private cue(p: Pos) {
    const n = this.narr!;
    const sectionChanged = this.pos?.s !== p.s || this.lit.length === 0;
    this.pos = p;
    this.switching = !this.voice.paused;
    this.voice.src = audioUrl(this.o.lessonId, p, n.sections[p.s].chunks[p.c].key);
    this.voice.dataset.pos = `${p.s}/${p.c}`;
    this.voice.defaultPlaybackRate = this.rate;
    this.secEl.textContent = label(n, p.s, this.o.title);
    if (sectionChanged) this.light(p.s);
    this.status(this.wanted ? "Preparing the audio…" : "");
    this.updateMediaSession();
  }

  private go(p: Pos | null) {
    if (!p || !this.narr) return;
    this.cue(p);
    if (this.wanted) this.start();
  }

  private ended() {
    const next = this.narr && this.pos ? nextChunk(this.narr, this.pos) : null;
    if (!next) {
      this.wanted = false;
      this.syncBed();
      this.paintPlay();
      this.status("Finished. Press play to hear it again from here.");
      this.voice.removeAttribute("src");
      return;
    }
    this.go(next);
  }

  /** The element says only "error"; ask the server what went wrong. */
  private async failed() {
    if (!this.voice.getAttribute("src")) return;
    this.wanted = false;
    this.syncBed();
    this.paintPlay();
    let msg = "Could not play this part. Press play to try again.";
    try {
      const r = await fetch(this.voice.src, { headers: { Range: "bytes=0-0" } });
      const body = (await r.json().catch(() => null)) as { code?: string } | null;
      if (body?.code === "narration_changed") msg = "This lesson has changed. Reload the page to listen.";
      else if (body?.code === "tts_unavailable") msg = "The voice service isn't answering. Press play to try again in a minute.";
    } catch {
      msg = "The connection dropped. Press play to try again.";
    }
    this.voice.removeAttribute("src");
    this.status(msg, true);
  }

  private syncBed() {
    const on = this.wanted && this.beat;
    if (on && this.bed.paused) {
      if (!this.bed.getAttribute("src")) this.bed.src = BED;
      this.bed.play().catch(() => {});
    } else if (!on && !this.bed.paused) {
      this.bed.pause();
    }
  }

  private close() {
    this.pause();
    this.light(-1);
    this.bar.hidden = true;
    this.button.setAttribute("aria-expanded", "false");
    this.button.focus();
  }

  // ---------- options ----------

  private cycleRate() {
    this.rate = RATES[(RATES.indexOf(this.rate) + 1) % RATES.length] ?? 1;
    store("listen.rate", this.rate);
    this.voice.playbackRate = this.voice.defaultPlaybackRate = this.rate;
    this.paintRate();
  }

  private toggleBeat() {
    this.beat = !this.beat;
    store("listen.beat", this.beat);
    this.syncBed();
    this.paintBeat();
  }

  private key(e: KeyboardEvent) {
    if (e.target instanceof HTMLButtonElement && (e.key === "Enter" || e.key === " ")) {
      if (e.key === " " && e.target !== this.playBtn) {
        e.preventDefault();
        this.playBtn.click();
      }
      return;
    }
    if (e.key === " ") {
      e.preventDefault();
      this.playBtn.click();
    } else if (e.key === "ArrowLeft") {
      e.preventDefault();
      this.prevBtn.click();
    } else if (e.key === "ArrowRight") {
      e.preventDefault();
      this.nextBtn.click();
    } else if (e.key === "Escape") {
      this.close();
    }
  }

  // ---------- painting ----------

  private status(msg: string, err = false) {
    this.statusEl.textContent = msg;
    this.statusEl.classList.toggle("err", err);
  }

  private paintPlay() {
    this.playBtn.replaceChildren(icon(this.wanted ? icons.pause : icons.play));
    const t = this.wanted ? "Pause" : "Play";
    this.playBtn.title = t;
    this.playBtn.setAttribute("aria-label", t);
    this.button.classList.toggle("on", this.wanted);
    if ("mediaSession" in navigator) navigator.mediaSession.playbackState = this.wanted ? "playing" : "paused";
  }

  private paintRate() {
    this.rateBtn.textContent = `${this.rate}×`;
    this.rateBtn.setAttribute("aria-label", `Reading speed ${this.rate} times; press for the next speed`);
  }

  private paintBeat() {
    this.beatBtn.setAttribute("aria-pressed", String(this.beat));
    this.beatBtn.classList.toggle("on", this.beat);
    this.beatBtn.title = this.beat ? "Background beat: on" : "Background beat: off";
  }

  // ---------- the page: which section is where ----------

  /** Each section's first element in the article, or null if not found. */
  private anchors(): (Element | null)[] {
    const a = this.o.article;
    const h2s = [...a.querySelectorAll("h2")];
    const hrs = [...a.querySelectorAll("hr")];
    return (this.narr?.sections ?? []).map((sec) => {
      if (sec.heading < 0) return a.firstElementChild;
      const head = h2s[sec.heading];
      if (!head) return null;
      if (!sec.after_rule) return head;
      return hrs.find((hr) => head.compareDocumentPosition(hr) & Node.DOCUMENT_POSITION_FOLLOWING) ?? null;
    });
  }

  /** The article's direct child that holds el. */
  private top(el: Element | null): Element | null {
    while (el && el.parentElement !== this.o.article) el = el.parentElement;
    return el;
  }

  /** The section at the top of the reading area. */
  private inView(): number {
    const tops = this.anchors().map((a) => this.top(a));
    const edge = (this.o.scroller?.getBoundingClientRect().top ?? 0) + 80;
    let at = 0;
    tops.forEach((el, i) => {
      if (el && el.getBoundingClientRect().top <= edge) at = i;
    });
    return at;
  }

  /** Outlines section s (none for -1), opens Chapter 0 if it is that, and scrolls to it. */
  private light(s: number) {
    for (const el of this.lit) el.classList.remove("listen-on");
    this.lit = [];
    if (s < 0 || !this.narr) return;
    const tops = this.anchors().map((a) => this.top(a));
    const first = tops[s];
    // A lesson's first section can be its title alone, with nothing on the
    // page before the first heading: then it starts where the next one does.
    if (!first || tops[s + 1] === first) return;
    const end = tops.slice(s + 1).find((t) => t && t !== first) ?? null;
    for (let el: Element | null = first; el && el !== end; el = el.nextElementSibling) {
      el.classList.add("listen-on");
      this.lit.push(el);
    }
    if (this.narr.sections[s].chapter0 && first instanceof HTMLDetailsElement) first.open = true;
    // Follow along, unless the text is not on screen (the code view on a phone).
    if (this.o.article.offsetParent !== null) first.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  // ---------- lock screen and headphones ----------

  private setupMediaSession() {
    if (!("mediaSession" in navigator)) return;
    const ms = navigator.mediaSession;
    const set = (a: MediaSessionAction, f: (() => void) | null) => {
      try {
        ms.setActionHandler(a, f);
      } catch {
        /* not supported here */
      }
    };
    set("play", () => void this.play());
    set("pause", () => this.pause());
    set("stop", () => this.pause());
    set("previoustrack", () => this.prevBtn.click());
    set("nexttrack", () => this.nextBtn.click());
  }

  private updateMediaSession() {
    if (!("mediaSession" in navigator) || !this.narr || !this.pos) return;
    const sec = this.narr.sections[this.pos.s];
    navigator.mediaSession.metadata = new MediaMetadata({
      title: sec.title || this.o.title,
      artist: this.o.title,
      album: this.o.trackTitle,
    });
  }

  dispose() {
    this.wanted = false;
    for (const a of [this.voice, this.bed]) {
      a.pause();
      a.removeAttribute("src");
      a.load();
    }
    this.light(-1);
    if ("mediaSession" in navigator) {
      navigator.mediaSession.metadata = null;
      for (const a of ["play", "pause", "stop", "previoustrack", "nexttrack"] as MediaSessionAction[]) {
        try {
          navigator.mediaSession.setActionHandler(a, null);
        } catch {
          /* not supported */
        }
      }
    }
  }
}
