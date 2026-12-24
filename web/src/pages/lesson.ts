import { api, ApiError, quizHref, type CheckResponse, type Lesson, type ProjectStatus, type TestResult } from "../api";
import { CodeEditor } from "../components/editor";
import { DrillBox } from "../components/drillbox";
import { addGlossary } from "../components/glossary";
import { drillSyntax, drillsText, firstLine, splitDrills, type DrillDoc } from "../drillsplit";
import { keyBar } from "../components/keybar";
import { Listener } from "../components/listen";
import { FilesPanel, STEP_LABELS, stepNotice } from "../components/project";
import { TermView } from "../components/terminal";
import { clear, h, html, icon, toast } from "../dom";
import { showReward, xpText } from "../game";
import { clock } from "./arena";
import { icons } from "../icons";
import { appUrl } from "../projectfiles";
import { navigate, type Page } from "../router";
import type { Shell } from "../shell";
import { store, stored } from "../theme";

type MView = "lesson" | "code" | "term";


/** True when the layout is showing one pane at a time (see app.css). */
const narrow = () => window.matchMedia("(max-width: 860px)").matches;

interface FileState {
  mtime: number;
  dirty: boolean;
  saving: Promise<void> | null;
  tab: HTMLButtonElement;
  dot: HTMLElement;
}

export async function lessonPage(shell: Shell, id: string): Promise<Page> {
  shell.setActive(id.split("/")[1] === "arena" ? "arena" : id.split("/")[0]);
  shell.setFill(true);
  const root = shell.content;
  clear(root);
  root.append(h("div", { class: "skel", style: "height:44px" }), h("div", { class: "skel", style: "flex:1" }));

  let lesson: Lesson;
  try {
    lesson = await api.lesson(id);
  } catch (e) {
    if (e instanceof ApiError && e.code === "challenge_not_started") {
      // A challenge opens from the arena, where its clock is started.
      navigate("/arena", { replace: true });
      return {};
    }
    clear(root);
    root.append(
      h(
        "div",
        { class: "empty" },
        h("h2", null, e instanceof ApiError && e.status === 404 ? "No such lesson" : "Could not load the lesson"),
        h("p", null, String(e instanceof Error ? e.message : e)),
      ),
    );
    return {};
  }
  if (lesson.kind === "quiz") {
    navigate(quizHref(lesson.id), { replace: true });
    return {};
  }
  return new LessonView(shell, lesson).page();
}

class LessonView {
  private split!: HTMLElement;
  private keys!: HTMLElement;
  private viewBtns!: Record<MView, HTMLElement>;
  private editor!: CodeEditor;
  private term: TermView;
  private files = new Map<string, FileState>();
  private active = "";
  private saveTimer = 0;
  private pollTimer = 0;
  private disposed = false;

  private statusBadge = h("span", { class: "badge" });
  private xpBadge = h("span", { class: "badge xp" });
  private saveState = h("span", { class: "save-state" }, "saved");
  private hintsBox = h("div", { class: "hints" });
  private resultsBox = h("div", { class: "results" });
  private resultsCount = h("span", { class: "count", hidden: true });
  // Practice drills: one box per drill in the lesson text, over the pieces
  // of the drill file. trail is each piece's trailing blank lines, kept out of
  // the box and put back on save.
  private drillDoc: DrillDoc | null = null;
  private drillBoxes = new Map<number, DrillBox>();
  private drillTrail = new Map<number, string>();
  private termTab!: HTMLButtonElement;
  private resultsTab!: HTMLButtonElement;
  private checkBtn!: HTMLButtonElement;
  // Arena only: the countdown, and how far this clock is from the server's.
  private clockBadge = h("span", { class: "badge clock num", hidden: true });
  private clockTimer = 0;
  private skew = 0;
  private listener: Listener | null = null;
  // Project steps only: the list of all its files, and the notice over the text.
  private filesPanel: FilesPanel | null = null;
  private fileTabs!: HTMLElement;
  private noticeBox = h("div", null);

  constructor(
    private shell: Shell,
    private lesson: Lesson,
  ) {
    this.term = new TermView(`lesson/${lesson.id}`);
  }

  page(): Page {
    this.render();
    return {
      beforeLeave: () => {
        void this.flush();
        return true;
      },
      dispose: () => this.dispose(),
    };
  }

  private render() {
    const l = this.lesson;
    const root = this.shell.content;
    clear(root);
    this.paintStatus();

    // ---- header
    const go = (href: string) => (e: Event) => {
      e.preventDefault();
      navigate(href);
    };
    const head = h(
      "div",
      { class: "lesson-head" },
      h(
        "div",
        { class: "crumbs" },
        h(
          "span",
          { class: "lbl" },
          h("a", { href: l.arena ? "/arena" : `/track/${l.lang}`, onclick: go(l.arena ? "/arena" : `/track/${l.lang}`), style: "color:inherit" }, l.track_title),
          ` · ${l.section_title} · `,
          h("span", { style: "text-transform:none;letter-spacing:0.02em" }, l.workspace),
        ),
        h("h1", { title: l.title }, l.title),
      ),
      l.project ? h("span", { class: "badge" }, STEP_LABELS[l.project.step]) : null,
      this.xpBadge,
      this.clockBadge,
      this.statusBadge,
      l.arena
        ? h(
            "div",
            { class: "nav-btns" },
            h("button", { class: "btn ghost", onclick: () => navigate("/arena") }, icon(icons.left), "Arena"),
            (this.forfeitBtn = h("button", { class: "btn ghost", title: "Give up this attempt", onclick: () => void this.forfeit() }, "Forfeit")),
          )
        : h(
            "div",
            { class: "nav-btns" },
            h("button", { class: "btn ghost", disabled: !l.prev, title: l.prev?.title ?? "", onclick: () => l.prev && navigate(`/learn/${l.prev.id}`) }, icon(icons.left), "Prev"),
            h("button", { class: "btn ghost", disabled: !l.next, title: l.next?.title ?? "", onclick: () => l.next && navigate(`/learn/${l.next.id}`) }, "Next", icon(icons.right)),
          ),
    );
    if (l.arena) this.startClock(l.arena.now);

    // ---- left: explanation
    let article!: HTMLElement;
    const left = h(
      "section",
      { class: "pane" },
      h(
        "div",
        { class: "pane-scroll" },
        this.noticeBox,
        (article = html("article", "prose", l.html)),
        l.hints_total > 0 ? this.hintsBox : null,
        l.source_html ? html("div", "source", l.source_html) : null,
        h(
          "div",
          { class: "lesson-foot" },
          l.prev ? h("a", { class: "btn", href: `/learn/${l.prev.id}`, onclick: go(`/learn/${l.prev.id}`) }, icon(icons.left), l.prev.title) : h("span"),
          l.next ? h("a", { class: "btn", href: `/learn/${l.next.id}`, onclick: go(`/learn/${l.next.id}`) }, l.next.title, icon(icons.right)) : h("span"),
        ),
      ),
    );
    this.paintHints(l.hints);
    if (this.hasDrills()) this.mountDrills(article);
    addGlossary(article, l.words_html);
    // Listen: the button sits beside the title, the bar above the phone's
    // pane switcher so it stays in reach whichever pane is showing.
    this.listener = new Listener({ lessonId: l.id, title: l.title, trackTitle: l.track_title, article, scroller: left.querySelector(".pane-scroll") });
    head.querySelector(".crumbs")?.after(this.listener.button);

    // ---- right: editor over terminal/results
    const fileTabs = (this.fileTabs = h("div", { style: "display:flex;min-width:0;overflow-x:auto" }));
    for (const name of l.files) {
      const dot = h("span", { class: "dirty", hidden: true });
      const tab = h("button", { class: "tab", onclick: () => this.showFile(name) }, name, dot);
      if (!this.isDrills(name)) fileTabs.append(tab);
      this.files.set(name, { mtime: 0, dirty: false, saving: null, tab, dot });
    }

    const runBtn = l.run
      ? h("button", { class: "btn", title: `${l.run}  (Ctrl+Enter)`, onclick: () => this.run() }, icon(icons.play), "Run")
      : null;
    this.checkBtn = h(
      "button",
      { class: "btn primary", title: "Run the hidden tests  (Ctrl+Shift+Enter)", disabled: !l.has_tests, onclick: () => this.check() },
      icon(icons.check),
      "Check",
    );
    const resetBtn = l.project
      ? h("button", { class: "btn ghost", title: "Replace your code with finished code for every earlier step", onclick: () => void this.catchUp() }, icon(icons.reset), "Catch up")
      : h("button", { class: "btn ghost", title: "Restore the starter files", onclick: () => this.reset() }, icon(icons.reset));
    let filesBtn: HTMLElement | null = null;
    if (l.project) {
      const panel = (this.filesPanel = new FilesPanel({
        open: (name) => void this.openFile(name),
        create: (name) => void this.createFile(name),
        load: async () => (await this.projectStatus())?.files ?? [],
      }));
      filesBtn = h("button", { class: "tab files", title: "Every file in the project", onclick: () => panel.toggle() }, icon(icons.files), "Files");
    }
    const appBtn = l.project?.port
      ? h("button", { class: "btn", title: "Open the running app in a new tab", onclick: () => void this.openApp() }, icon(icons.open), "Open app")
      : null;

    const editorHost = h("div", { class: "editor-host" }, this.filesPanel?.el);
    const editorPane = h(
      "section",
      { class: "pane" },
      h("div", { class: "tabs" }, filesBtn, fileTabs, h("div", { class: "tools" }, this.saveState, resetBtn, runBtn, appBtn, this.checkBtn)),
      editorHost,
    );

    this.termTab = h("button", { class: "tab on", onclick: () => this.showBottom("term") }, "Terminal");
    this.resultsTab = h("button", { class: "tab", onclick: () => this.showBottom("results") }, "Results", this.resultsCount);
    this.resultsBox.hidden = true;
    this.resultsBox.append(
      h("div", { class: "empty" }, h("h2", null, "No results yet"), h("p", null, l.has_tests ? "Press Check to run the hidden tests." : "This lesson has no tests: explore freely.")),
    );
    const bottomPane = h(
      "section",
      { class: "pane" },
      h("div", { class: "tabs" }, this.termTab, this.resultsTab, h("div", { class: "tools" }, h("span", { class: "lbl" }, l.run ? `run: ${l.run}` : ""))),
      this.term.el,
      (this.keys = keyBar(this.term)),
      this.resultsBox,
    );

    const work = h("div", { class: "work", style: `--top:${stored("split.top", 58)}%` }, editorPane, this.gutter("h"), bottomPane);
    const split = h("div", { class: "split", style: `--left:${stored("split.left", 42)}%` }, left, this.gutter("v"), work);
    this.split = split;
    split.dataset.mview = stored("mview", "lesson") as string;
    root.append(head, split, this.listener.bar, this.viewBar());

    this.editor = new CodeEditor(editorHost, {
      onChange: () => this.markDirty(),
      onSave: () => void this.flush(),
      onRun: () => this.run(),
      onCheck: () => void this.check(),
    });
    void this.loadFiles();
    void this.term.mount();
    if (l.project) void this.projectStatus();
    this.pollTimer = window.setInterval(() => void this.poll(), 2500);
  }

  // ---------- files ----------

  private async loadFiles() {
    const first = this.lesson.files.find((f) => !this.isDrills(f));
    await Promise.all(
      this.lesson.files.map(async (name) => {
        try {
          const f = await api.readFile(this.lesson.id, name);
          if (this.disposed) return;
          this.setText(name, f.content, false);
          const st = this.files.get(name)!;
          st.mtime = f.mtime;
        } catch (e) {
          toast(`Could not open ${name}: ${e instanceof Error ? e.message : e}`, true);
        }
      }),
    );
    if (first && !this.disposed) {
      this.showFile(first);
      this.editor.focus();
    }
  }

  private showFile(name: string) {
    this.active = name;
    this.editor.show(name);
    for (const [n, st] of this.files) st.tab.classList.toggle("on", n === name);
  }

  private markDirty(name = this.active) {
    const st = this.files.get(name);
    if (!st) return;
    st.dirty = true;
    st.dot.hidden = false;
    this.paintSave();
    clearTimeout(this.saveTimer);
    this.saveTimer = window.setTimeout(() => void this.flush(), 700);
  }

  private paintSave() {
    const dirty = [...this.files.values()].some((f) => f.dirty);
    this.saveState.textContent = dirty ? "edited" : "saved";
    this.saveState.classList.toggle("dirty", dirty);
  }

  /** Save every edited file now. */
  private async flush() {
    clearTimeout(this.saveTimer);
    await Promise.all(
      [...this.files.entries()].map(async ([name, st]) => {
        if (st.saving) await st.saving;
        if (!st.dirty) return;
        st.dirty = false;
        const text = this.textOf(name);
        if (text === null) return; // the drill file has not loaded: nothing to save
        st.saving = api
          .writeFile(this.lesson.id, name, text)
          .then((r) => {
            st.mtime = r.mtime;
            if (!st.dirty) st.dot.hidden = true;
          })
          .catch((e) => {
            st.dirty = true;
            toast(`Save failed for ${name}: ${e instanceof Error ? e.message : e}`, true);
          })
          .finally(() => {
            st.saving = null;
            this.paintSave();
          });
        await st.saving;
      }),
    );
    this.paintSave();
  }

  /** Pick up edits made from the terminal (vim, nano, a script) unless the editor has unsaved changes. */
  private async poll() {
    if (document.hidden || this.disposed) return;
    let mt: Record<string, number>;
    try {
      mt = await api.mtimes(this.lesson.id, [...this.files.keys()].filter((n) => !this.lesson.files.includes(n)));
    } catch {
      return;
    }
    for (const [name, st] of this.files) {
      if (st.dirty || st.saving || !mt[name] || mt[name] <= st.mtime) continue;
      try {
        const f = await api.readFile(this.lesson.id, name);
        if (st.dirty || st.saving || this.disposed) continue;
        this.setText(name, f.content, true);
        st.mtime = f.mtime;
      } catch {
        /* next poll */
      }
    }
  }

  // ---------- actions ----------

  private async run() {
    if (!this.lesson.run) return;
    await this.flush();
    this.showBottom("term");
    if (this.lesson.project?.port && !(await this.portFree())) return;
    this.term.send(this.lesson.run + "\r");
  }

  // ---------- project steps ----------

  private async projectStatus(): Promise<ProjectStatus | null> {
    const p = this.lesson.project;
    if (!p) return null;
    let status: ProjectStatus | null = null;
    try {
      status = await api.project(this.lesson.id);
    } catch (e) {
      toast(`Could not read the project: ${e instanceof Error ? e.message : e}`, true);
    }
    if (this.disposed) return status;
    clear(this.noticeBox);
    const notice = stepNotice(p, status, () => void this.catchUp());
    if (notice) this.noticeBox.append(notice);
    return status;
  }

  /** Stop the app this terminal runs, and say so when another program holds its port. */
  private async portFree(): Promise<boolean> {
    if (!(await this.projectStatus())?.app_up) return true;
    this.term.send("\x03");
    let status: ProjectStatus | null = null;
    for (let i = 0; i < 6; i++) {
      await new Promise((r) => setTimeout(r, 400));
      status = await this.projectStatus();
      if (!status?.app_up) return true;
    }
    const pid = /process (\d+)/.exec(status?.app_by ?? "")?.[1];
    toast(`Port ${this.lesson.project?.port} is in use${status?.app_by ? ` by ${status.app_by}` : ""}. ${pid ? `Stop it with: kill ${pid}` : "Stop that program first."}`, true);
    return false;
  }

  private async openApp() {
    const p = this.lesson.project;
    if (!p) return;
    if (!p.reachable) {
      toast("The app opens at home or over Tailscale: use learnbox at the machine's own address.", true);
      return;
    }
    // Opened at once: a browser blocks a tab that opens after waiting.
    const tab = window.open("", "_blank");
    if ((await this.projectStatus())?.app_up) {
      if (tab) tab.location.href = appUrl(window.location, p.port);
      return;
    }
    tab?.close();
    toast("The app is not running. Press Run first.", true);
  }

  private async createFile(name: string) {
    try {
      await api.writeFile(this.lesson.id, name, "");
    } catch (e) {
      toast(`Could not create ${name}: ${e instanceof Error ? e.message : e}`, true);
      return;
    }
    await this.openFile(name);
  }

  /** Open any file of the project in a tab of its own. */
  private async openFile(name: string) {
    if (!this.files.has(name)) {
      let f;
      try {
        f = await api.readFile(this.lesson.id, name);
      } catch (e) {
        toast(`Could not open ${name}: ${e instanceof Error ? e.message : e}`, true);
        return;
      }
      if (this.disposed) return;
      const dot = h("span", { class: "dirty", hidden: true });
      const close = h("span", { class: "x", role: "button", title: "Close", onclick: (e: Event) => (e.stopPropagation(), void this.closeFile(name)) }, icon(icons.close));
      const tab = h("button", { class: "tab", onclick: () => this.showFile(name) }, name, dot, close);
      this.fileTabs.append(tab);
      this.files.set(name, { mtime: f.mtime, dirty: false, saving: null, tab, dot });
      this.setText(name, f.content, false);
    }
    this.showFile(name);
    this.files.get(name)?.tab.scrollIntoView({ block: "nearest", inline: "nearest" });
    this.editor.focus();
  }

  private async closeFile(name: string) {
    await this.flush();
    const st = this.files.get(name);
    if (!st || st.dirty) return; // could not be saved: keep it open
    st.tab.remove();
    this.files.delete(name);
    const first = [...this.files.keys()][0];
    if (this.active === name && first) this.showFile(first);
  }

  private async catchUp() {
    const p = this.lesson.project;
    if (!p) return;
    if (
      !confirm(
        `Catch up to "${this.lesson.title}"?\n\nYour ${p.title} code is replaced with finished code for every earlier step. Your version is kept on a Git branch. If this step uses the database, you get a fresh one.`,
      )
    )
      return;
    await this.flush();
    try {
      const r = await api.catchUp(this.lesson.id);
      for (const [name, st] of this.files) {
        const f = await api.readFile(this.lesson.id, name);
        this.setText(name, f.content, true);
        st.mtime = f.mtime;
        st.dirty = false;
        st.dot.hidden = true;
      }
      this.paintSave();
      this.term.restart(); // the server ended the project's shell
      p.behind = [];
      void this.projectStatus();
      toast(r.note || (r.kept ? `Caught up. Your version is in ${r.kept}` : "Caught up"), !!r.note);
    } catch (e) {
      toast(`Catch up failed: ${e instanceof Error ? e.message : e}`, true);
    }
  }

  private async check() {
    if (!this.lesson.has_tests || this.checkBtn.disabled) return;
    await this.flush();
    this.checkBtn.disabled = true;
    const label = this.checkBtn.lastChild as Text;
    label.textContent = "Checking";
    this.showBottom("results");
    clear(this.resultsBox);
    this.resultsBox.append(
      h(
        "div",
        { class: "empty" },
        h("h2", null, "Running tests"),
        h("p", null, this.lesson.lang === "rust" ? "Compiling first. The first build of a crate takes longest." : "One moment."),
      ),
    );
    try {
      const r = await api.check(this.lesson.id);
      if (this.disposed) return;
      if (this.lesson.arena && r.challenge) {
        this.lesson.arena = { now: r.now ?? this.lesson.arena.now, challenge: r.challenge };
        if (r.outcome === "lost" || !r.result) return this.timeUp();
        this.startClock(this.lesson.arena.now);
      }
      const wasPassed = this.lesson.status === "passed";
      this.lesson.status = r.status;
      this.lesson.attempts = r.attempts;
      this.paintStatus();
      this.paintResults(r);
      showReward(r.reward);
      if (r.result?.passed && !wasPassed) {
        this.shell.invalidateTracks();
        this.lesson.hint_cost = 0; // hints read from here on are free
        this.paintHints(this.lesson.hints);
      }
    } catch (e) {
      clear(this.resultsBox);
      this.resultsBox.append(h("div", { class: "empty" }, h("h2", null, "Check failed to run"), h("p", null, e instanceof Error ? e.message : String(e))));
    } finally {
      this.checkBtn.disabled = false;
      label.textContent = "Check";
    }
  }

  private async hint() {
    try {
      const r = await api.hint(this.lesson.id);
      this.lesson.hints = r.hints;
      this.lesson.xp = r.xp;
      this.lesson.hint_cost = r.hint_cost;
      this.paintStatus();
      this.paintHints(r.hints);
      this.hintsBox.lastElementChild?.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } catch (e) {
      toast(`Hint failed: ${e instanceof Error ? e.message : e}`, true);
    }
  }

  private async reset() {
    if (!confirm(`Reset ${this.lesson.title} to the starter files?\n\nYour current files are moved to ~/learn/.reset-backups, not deleted.`)) return;
    clearTimeout(this.saveTimer);
    for (const st of this.files.values()) st.dirty = false;
    try {
      const r = await api.reset(this.lesson.id);
      for (const name of this.lesson.files) {
        const f = await api.readFile(this.lesson.id, name);
        this.setText(name, f.content, true);
        const st = this.files.get(name)!;
        st.mtime = f.mtime;
        st.dot.hidden = true;
      }
      for (const box of this.drillBoxes.values()) box.setResult(undefined);
      this.paintSave();
      this.term.restart(); // the server ended the shell that sat in the old directory
      toast(r.backup ? `Reset. Previous files saved to ${r.backup}` : "Reset to starter files");
    } catch (e) {
      toast(`Reset failed: ${e instanceof Error ? e.message : e}`, true);
    }
  }

  // ---------- arena ----------

  private forfeitBtn: HTMLButtonElement | null = null;

  /** Runs the countdown while an attempt is on; hides it otherwise. */
  private startClock(serverNow: string) {
    clearInterval(this.clockTimer);
    const c = this.lesson.arena?.challenge;
    const running = c?.state === "active" && !!c.deadline;
    this.clockBadge.hidden = !running;
    if (this.forfeitBtn) this.forfeitBtn.hidden = !running;
    if (!c || !running) return;
    this.skew = new Date(serverNow).getTime() - Date.now();
    const total = c.minutes * 60_000;
    const tick = () => {
      const t = clock(c.deadline!, this.skew);
      this.clockBadge.textContent = t.text;
      this.clockBadge.classList.toggle("low", t.ms < total / 5);
      if (t.ms === 0) this.timeUp();
    };
    tick();
    this.clockTimer = window.setInterval(tick, 250);
  }

  private timeUp() {
    clearInterval(this.clockTimer);
    if (this.disposed) return;
    const c = this.lesson.arena?.challenge;
    toast(`Time is up: "${this.lesson.title}" is lost. You can try again after a ${c?.cooldown_minutes ?? 3} minute cooldown.`, true);
    navigate("/arena");
  }

  private async forfeit() {
    if (!confirm("Forfeit this attempt?\n\nIt counts as a loss, and the cooldown starts.")) return;
    try {
      await api.forfeitChallenge(this.lesson.id);
      clearInterval(this.clockTimer);
      navigate("/arena");
    } catch (e) {
      toast(`Forfeit failed: ${e instanceof Error ? e.message : e}`, true);
    }
  }

  // ---------- painting ----------

  private paintStatus() {
    const s = this.lesson.status;
    this.statusBadge.className = `badge ${s === "passed" ? "passed" : s === "started" ? "started" : ""}`;
    this.statusBadge.textContent = !this.lesson.has_tests ? "reading" : s === "passed" ? "passed" : this.lesson.attempts ? `${this.lesson.attempts} attempt${this.lesson.attempts === 1 ? "" : "s"}` : "in progress";
    const { xp, xp_full } = this.lesson;
    this.xpBadge.hidden = !xp_full || !this.lesson.has_tests;
    this.xpBadge.textContent = s === "passed" ? `${xp} XP earned` : `worth ${xp} XP`;
    this.xpBadge.classList.toggle("cut", xp < xp_full);
    this.xpBadge.title = xp < xp_full ? `${xp_full} XP less ${xp_full - xp} for hints` : "";
  }

  private paintHints(hints: string[]) {
    const total = this.lesson.hints_total;
    clear(this.hintsBox);
    this.hintsBox.append(
      h(
        "div",
        { class: "phead" },
        h("h2", null, "Hints"),
        h("span", { class: "lbl" }, `${hints.length} / ${total}`),
        hints.length < total
          ? h(
              "button",
              { class: "btn am", title: this.lesson.hint_cost ? `Costs ${this.lesson.hint_cost} XP on this lesson` : "", onclick: () => void this.hint() },
              icon(icons.bulb),
              hints.length ? "Another hint" : "Show a hint",
              this.lesson.hint_cost ? ` · −${this.lesson.hint_cost} XP` : "",
            )
          : null,
      ),
      ...hints.map((hint) => html("div", "hint", hint)),
    );
  }

  private paintResults(r: CheckResponse) {
    const res = r.result;
    // Drill results go to their boxes in the lesson text; the Results tab
    // is the task's.
    const tests = this.routeDrillTests(res?.tests ?? []);
    const drillsFailing = [...this.drillBoxes.values()].filter((b) => b.el.classList.contains("bad")).length;
    const failed = tests.filter((t) => !t.passed).length;
    if (!res) return;
    const secs = (res.duration_ms / 1000).toFixed(1);

    let headline: string;
    let cls: string;
    switch (res.status) {
      case "passed":
        headline = `All ${tests.length} tests passed`;
        cls = "passed";
        break;
      case "failed":
        headline =
          failed || !drillsFailing
            ? `${failed} of ${tests.length} tests failing`
            : `The task passes; ${drillsFailing} drill${drillsFailing === 1 ? "" : "s"} in the lesson still failing`;
        cls = "failed";
        break;
      case "timeout":
        headline = "Timed out";
        cls = "failed";
        break;
      default:
        headline = tests.length
          ? this.lesson.lang === "rust"
            ? "The task does not compile yet; the drills in the lesson ran on their own"
            : "The task's tests could not run yet; the drills in the lesson ran on their own"
          : this.lesson.lang === "rust" ? "Did not compile" : "Tests could not run";
        cls = "failed";
    }

    this.resultsCount.hidden = false;
    this.resultsCount.className = `count ${res.passed ? "passed" : "failed"}`;
    this.resultsCount.textContent = tests.length ? `${tests.length - failed}/${tests.length}` : "!";

    const next = this.lesson.next;
    clear(this.resultsBox);
    if (r.outcome === "won") {
      headline = `Challenge won · +${xpText(r.challenge_xp ?? 0)}`;
    }
    this.resultsBox.append(
      h(
        "div",
        { class: "res-summary" },
        h("span", { class: `big ${cls}` }, headline),
        h("span", { class: "lbl" }, `${secs}s · attempt ${r.attempts}`),
        res.passed && this.lesson.arena
          ? h("button", { class: "btn primary", style: "margin-left:auto", onclick: () => navigate("/arena") }, "Back to the arena", icon(icons.right))
          : res.passed && next
            ? h("button", { class: "btn primary", style: "margin-left:auto", onclick: () => navigate(`/learn/${next.id}`) }, "Next lesson", icon(icons.right))
            : null,
      ),
      ...this.testRows(tests),
    );
    const raw = h("details", { class: "raw", open: !tests.length || res.status === "timeout" }, h("summary", { class: "lbl" }, "Raw output"), h("pre", { class: "raw-out" }, res.output || "(no output)"));
    this.resultsBox.append(raw);
    if (res.status === "timeout") {
      this.resultsBox.prepend(h("div", { class: "banner", style: "margin:12px 16px 0" }, "The tests did not finish in time. Look for an infinite loop, or a program waiting for input()."));
    }
  }

  private testRows(tests: TestResult[]): HTMLElement[] {
    return tests.map((t) =>
      h(
        "div",
        { class: t.passed ? "test ok" : "test bad" },
        h("span", { class: "mk" }, t.passed ? "✓" : "✗"),
        h("div", { style: "min-width:0" }, t.name, ...(!t.passed && t.message ? [h("pre", null, t.message)] : [])),
      ),
    );
  }

  // ---------- practice drills ----------

  private hasDrills(): boolean {
    return (this.lesson.drills?.length ?? 0) > 0;
  }

  /** Practice drills live in this file; they are edited in the lesson text, not in a tab. */
  private get drillFile(): string {
    return this.lesson.drill_file ?? "src/drills.rs";
  }

  private isDrills(name: string): boolean {
    return name === this.drillFile && this.hasDrills();
  }

  /** Put a box in each "::drill" slot the server rendered into the text. */
  private mountDrills(article: HTMLElement) {
    const drills = new Map((this.lesson.drills ?? []).map((d) => [d.n, d]));
    for (const slot of article.querySelectorAll<HTMLElement>(".drill-slot")) {
      for (const n of (slot.dataset.drills ?? "").split(" ").map(Number)) {
        const d = drills.get(n);
        if (!d || this.drillBoxes.has(n)) continue;
        const box = new DrillBox(
          d,
          {
            onChange: () => {
              this.markDirty(this.drillFile);
              this.paintDrillLines();
            },
            onSave: () => void this.flush(),
            onRunDrill: (k) => void this.runDrill(k),
            onCheck: () => void this.check(),
          },
          this.drillFile,
        );
        this.drillBoxes.set(n, box);
        slot.append(box.el);
      }
    }
  }

  /** Load a file's text into the side editor, or, for the drill file, into the boxes. */
  private setText(name: string, text: string, replace: boolean) {
    if (!this.isDrills(name)) {
      this.editor.setFile(name, text, { replace });
      return;
    }
    const syn = drillSyntax(this.drillFile);
    this.drillDoc = splitDrills(text, syn);
    // Shared code (types, use or import lines) after the file's opening
    // comment: shown read-only in each box, unfolded in the first.
    const shared = this.drillDoc.head.replace(syn.intro, "").trim();
    let first = true;
    for (const box of this.drillBoxes.values()) {
      box.setShared(shared, first);
      first = false;
    }
    for (const [n, box] of this.drillBoxes) {
      const piece = this.drillDoc.pieces.find((p) => p.n === n);
      box.setMissing(!piece);
      if (!piece) continue;
      const trail = /\s*$/.exec(piece.body)?.[0] ?? "";
      this.drillTrail.set(n, trail);
      box.setBody(piece.body.slice(0, piece.body.length - trail.length));
    }
    this.paintDrillLines();
  }

  /** Each box's text with its piece's trailing blank lines put back. */
  private drillBodies(): Map<number, string> {
    return new Map([...this.drillBoxes].map(([n, box]) => [n, box.body() + (this.drillTrail.get(n) ?? "")]));
  }

  /** A file's text to save; null for the drill file before it has loaded. */
  private textOf(name: string): string | null {
    if (!this.isDrills(name)) return this.editor.text(name);
    return drillsText(this.drillDoc, this.drillBodies());
  }

  /** Each box's gutter counts from where its piece starts in the file. */
  private paintDrillLines() {
    const text = drillsText(this.drillDoc, this.drillBodies());
    if (text === null) return;
    const doc = splitDrills(text, drillSyntax(this.drillFile));
    for (const [n, box] of this.drillBoxes) box.setFirstLine(firstLine(doc, n));
  }

  /** Hand drill tests (named "drill N ...") to their boxes; return the rest. */
  private routeDrillTests(tests: TestResult[]): TestResult[] {
    if (!this.hasDrills()) return tests;
    const byDrill = new Map<number, TestResult[]>();
    const task: TestResult[] = [];
    for (const t of tests) {
      const m = /^drill (\d+) /.exec(t.name);
      if (!m) {
        task.push(t);
        continue;
      }
      const n = Number(m[1]);
      byDrill.set(n, [...(byDrill.get(n) ?? []), t]);
    }
    for (const [n, ts] of byDrill) this.drillBoxes.get(n)?.setResult(ts);
    return task;
  }

  // runDrill builds and tests one drill. It is practice: it does not count as
  // an attempt, and only that drill's box changes.
  private async runDrill(n: number) {
    const box = this.drillBoxes.get(n);
    if (!box || box.el.dataset.running) return;
    box.el.dataset.running = "1";
    box.setResult("running");
    let tests: TestResult[];
    try {
      await this.flush();
      const res = (await api.drill(this.lesson.id, n)).result;
      tests = res.tests ?? [];
      if (res.status === "timeout") tests = [{ name: "", passed: false, message: "Timed out: look for a loop that never ends." }];
      else if (!tests.length) tests = [{ name: "", passed: false, message: res.output || "The drill could not run." }];
    } catch (e) {
      tests = [{ name: "", passed: false, message: e instanceof Error ? e.message : String(e) }];
    }
    delete box.el.dataset.running;
    if (this.disposed) return;
    box.setResult(tests);
  }

  private showBottom(which: "term" | "results") {
    const t = which === "term";
    this.termTab.classList.toggle("on", t);
    this.resultsTab.classList.toggle("on", !t);
    this.term.el.hidden = !t;
    this.keys.hidden = !t;
    this.resultsBox.hidden = t;
    if (t) requestAnimationFrame(() => this.term.resize());
    // On a phone Run and Check are pressed in the Code pane but their output
    // lands in this one, so the press would look like it did nothing. Follow
    // the output across.
    if (narrow()) this.showView("term");
  }

  /**
   * On a phone the three panes do not fit side by side, so one shows at a
   * time and this bar picks which. It is inert on wide screens (CSS hides it)
   * and the split keeps its two gutters there.
   */
  private viewBar(): HTMLElement {
    const mk = (key: MView, label: string, glyph: HTMLElement | string) =>
      h("button", { class: "vbtn", type: "button", onclick: () => this.showView(key) }, glyph, h("span", null, label));
    this.viewBtns = {
      lesson: mk("lesson", "Lesson", icon(icons.book)),
      code: mk("code", "Code", icon(icons.code)),
      term: mk("term", "Terminal", icon(icons.terminal)),
    };
    const bar = h("nav", { class: "viewbar", "aria-label": "Panel" }, this.viewBtns.lesson, this.viewBtns.code, this.viewBtns.term);
    this.markView(this.split.dataset.mview as MView);
    return bar;
  }

  private showView(key: MView) {
    this.split.dataset.mview = key;
    store("mview", key);
    this.markView(key);
    // xterm measured itself while display:none and would render one column
    // wide; the same applies to CodeMirror's scroller.
    if (key === "term") {
      this.term.resize();
      this.term.focus();
    }
  }

  private markView(key: MView) {
    for (const [k, el] of Object.entries(this.viewBtns)) el.classList.toggle("on", k === key);
  }

  /** Drag handle between panes; sizes are remembered as percentages. */
  private gutter(dir: "v" | "h"): HTMLElement {
    const g = h("div", { class: dir === "v" ? "gutter" : "gutter h", role: "separator" });
    g.addEventListener("pointerdown", (e) => {
      const container = g.parentElement!;
      const rect = container.getBoundingClientRect();
      g.setPointerCapture(e.pointerId);
      g.classList.add("drag");
      const move = (ev: PointerEvent) => {
        const p =
          dir === "v"
            ? ((ev.clientX - rect.left) / rect.width) * 100
            : ((ev.clientY - rect.top) / rect.height) * 100;
        const clamped = Math.max(18, Math.min(82, p));
        container.style.setProperty(dir === "v" ? "--left" : "--top", `${clamped}%`);
        store(dir === "v" ? "split.left" : "split.top", Math.round(clamped));
        this.term.resize();
      };
      const up = () => {
        g.classList.remove("drag");
        g.removeEventListener("pointermove", move);
        g.removeEventListener("pointerup", up);
      };
      g.addEventListener("pointermove", move);
      g.addEventListener("pointerup", up);
    });
    return g;
  }

  private dispose() {
    this.disposed = true;
    clearInterval(this.pollTimer);
    clearInterval(this.clockTimer);
    // The boxes hold the drill file's text: destroy them once it is saved.
    void this.flush().finally(() => {
      for (const box of this.drillBoxes.values()) box.destroy();
    });
    this.term.dispose();
    this.editor?.destroy();
    this.listener?.dispose();
  }
}
