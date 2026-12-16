// One practice drill inside the lesson text: what to write, a small editor
// holding just that drill's function, its Run button and its result. The
// page owns the drill file (src/drills.rs or drills.py); a box only holds its
// own piece (see drillsplit.ts).
import { minimalSetup } from "codemirror";
import { EditorView, highlightActiveLine, lineNumbers } from "@codemirror/view";
import { Compartment, EditorState, Prec } from "@codemirror/state";
import { bracketMatching, indentOnInput } from "@codemirror/language";
import { rust } from "@codemirror/lang-rust";
import { python } from "@codemirror/lang-python";
import type { Drill, TestResult } from "../api";
import { h } from "../dom";
import { sharedExtensions, type EditorHooks } from "./editor";

export interface DrillHooks {
  onChange: () => void;
  onSave: () => void;
  onRunDrill: (n: number) => void;
  onCheck: () => void;
}

/** Text with `backticks` as inline code, without innerHTML. */
function withCode(text: string): (string | HTMLElement)[] {
  return text.split("`").map((part, i) => (i % 2 ? h("code", null, part) : part));
}

/** The gutter shows the drill file's line numbers, so an error's line is one the learner can find. */
const gutterFrom = (first: number) => lineNumbers({ formatNumber: (n) => String(n + first - 1) });

export class DrillBox {
  readonly el: HTMLElement;
  private view: EditorView;
  private gutter = new Compartment();
  private first = 1;
  private silent = false;
  private runBtn: HTMLButtonElement;
  private mark = h("span", { class: "mk" }, "·");
  private result = h("div", { class: "drill-result" });
  private missing = h("p", { class: "drill-missing", hidden: true });
  private host = h("div", { class: "drill-editor" });
  private shared = h("details", { class: "drill-shared", hidden: true });

  constructor(
    readonly drill: Drill,
    hooks: DrillHooks,
    /** The drill file: src/drills.rs or drills.py. */
    private readonly file = "src/drills.rs",
  ) {
    const n = drill.n;
    const py = file.endsWith(".py");
    const editorHooks: EditorHooks = {
      onChange: hooks.onChange,
      onSave: hooks.onSave,
      onRun: () => hooks.onRunDrill(n),
      onCheck: hooks.onCheck,
    };
    const runTitle = py ? "Test just this drill  (Ctrl+Enter)" : "Build and test just this drill  (Ctrl+Enter)";
    this.runBtn = h("button", { class: "btn", title: runTitle, onclick: () => hooks.onRunDrill(n) }, "Run");
    this.missing.append(
      "This drill's ",
      h("code", null, `${py ? "#" : "///"} Drill ${n}:`),
      ` line is missing from ${file}. Reset the lesson to get it back.`,
    );
    this.el = h(
      "div",
      { class: "drill-box", id: `drill-${n}` },
      h(
        "div",
        { class: "drill-head" },
        this.mark,
        h("span", { class: "lbl" }, `Drill ${n}`),
        h("span", { class: "drill-task" }, ...withCode(drill.task || drill.name)),
        this.runBtn,
      ),
      drill.uses ? h("div", { class: "drill-uses" }, "uses ", ...withCode(drill.uses)) : null,
      this.missing,
      this.shared,
      this.host,
      this.result,
    );
    this.view = new EditorView({
      parent: this.host,
      state: EditorState.create({
        doc: "",
        extensions: [
          minimalSetup,
          this.gutter.of(gutterFrom(1)),
          highlightActiveLine(),
          bracketMatching(),
          indentOnInput(),
          ...sharedExtensions(editorHooks),
          Prec.highest(EditorView.theme({ "&": { height: "auto" } })),
          py ? python() : rust(),
          EditorView.updateListener.of((u) => {
            if (u.docChanged && !this.silent) hooks.onChange();
          }),
        ],
      }),
    });
  }

  /** Replace the editor's text; not an edit, so it does not mark the file changed. */
  setBody(text: string) {
    if (text === this.body()) return;
    this.silent = true;
    try {
      const sel = Math.min(this.view.state.selection.main.head, text.length);
      this.view.dispatch({ changes: { from: 0, to: this.view.state.doc.length, insert: text }, selection: { anchor: sel } });
    } finally {
      this.silent = false;
    }
  }

  /**
   * The code above the first drill in the drill file (types the drills use),
   * shown read-only; open shows it unfolded.
   */
  setShared(code: string, open: boolean) {
    this.shared.hidden = !code;
    this.shared.open = open;
    this.shared.replaceChildren(h("summary", { class: "lbl" }, `Already written in ${this.file}`), h("pre", null, h("code", null, code)));
  }

  body(): string {
    return this.view.state.doc.toString();
  }

  /** The drill file's line the editor's first line is. */
  setFirstLine(line: number) {
    if (line < 1 || line === this.first) return;
    this.first = line;
    this.view.dispatch({ effects: this.gutter.reconfigure(gutterFrom(line)) });
  }

  /** The drill's marker line is gone from the file: nothing to edit or run. */
  setMissing(missing: boolean) {
    this.missing.hidden = !missing;
    this.host.hidden = missing;
    this.runBtn.disabled = missing;
  }

  setResult(r: TestResult[] | "running" | undefined) {
    this.result.replaceChildren();
    const running = r === "running";
    this.runBtn.disabled = running || !this.missing.hidden;
    this.runBtn.textContent = running ? "Running" : "Run";
    const tests = Array.isArray(r) ? r : [];
    const bad = tests.filter((t) => !t.passed);
    const state = running || !tests.length ? "" : bad.length ? "bad" : "ok";
    this.el.classList.toggle("ok", state === "ok");
    this.el.classList.toggle("bad", state === "bad");
    this.mark.textContent = running ? "…" : state === "ok" ? "✓" : state === "bad" ? "✗" : "·";
    if (running) this.result.append(h("span", { class: "lbl" }, "Building and testing this drill…"));
    else if (state === "ok") this.result.append(h("span", { class: "drill-pass" }, "Passed"));
    for (const t of bad) {
      if (t.message) this.result.append(h("pre", null, t.message));
    }
  }

  focus() {
    this.view.focus();
  }

  destroy() {
    this.view.destroy();
  }
}
