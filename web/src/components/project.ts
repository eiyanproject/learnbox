import type { ProjectInfo, ProjectStatus } from "../api";
import { clear, h } from "../dom";
import { matchFiles, nameProblem } from "../projectfiles";
import { navigate } from "../router";

export const STEP_LABELS: Record<ProjectInfo["step"], string> = {
  build: "Build",
  missing: "Missing parts",
  bug: "Bug",
  feature: "Feature",
  read: "Read",
};

/** The list of every file in the project, over the editor. */
export class FilesPanel {
  readonly el: HTMLElement;
  private files: string[] = [];
  private filter = h("input", { type: "search", placeholder: "Find a file", "aria-label": "Find a file", autocomplete: "off", spellcheck: "false", oninput: () => this.paint() });
  private list = h("div", { class: "files-list" });
  private newName = h("input", { type: "text", placeholder: "New file, such as app/routes.py", "aria-label": "Name of the new file", autocomplete: "off", spellcheck: "false" });
  private problem = h("p", { class: "files-problem", hidden: true });

  constructor(private hooks: { open: (name: string) => void; create: (name: string) => void; load: () => Promise<string[]> }) {
    this.el = h(
      "div",
      { class: "files-panel", hidden: true, role: "dialog", "aria-label": "Files in the project" },
      this.filter,
      this.list,
      h(
        "form",
        {
          onsubmit: (e: Event) => {
            e.preventDefault();
            this.create();
          },
        },
        this.newName,
        h("button", { class: "btn", type: "submit" }, "Create"),
      ),
      this.problem,
    );
    this.el.addEventListener("keydown", (e) => {
      if (e.key === "Escape") this.close();
    });
    this.filter.addEventListener("keydown", (e) => {
      const first = matchFiles(this.files, this.filter.value)[0];
      if (e.key === "Enter" && first) this.pick(first);
    });
  }

  toggle() {
    if (this.el.hidden) void this.show();
    else this.close();
  }

  close() {
    this.el.hidden = true;
  }

  private async show() {
    this.el.hidden = false;
    this.filter.value = "";
    this.problem.hidden = true;
    this.filter.focus();
    clear(this.list);
    this.list.append(h("p", { class: "files-none" }, "Loading"));
    this.files = await this.hooks.load();
    this.paint();
  }

  private paint() {
    clear(this.list);
    const hits = matchFiles(this.files, this.filter.value);
    if (!hits.length) this.list.append(h("p", { class: "files-none" }, this.files.length ? "No file has that name" : "No files to show"));
    for (const f of hits) {
      const cut = f.lastIndexOf("/") + 1;
      this.list.append(h("button", { type: "button", title: f, onclick: () => this.pick(f) }, h("span", { class: "dir" }, f.slice(0, cut)), f.slice(cut)));
    }
  }

  private pick(name: string) {
    this.close();
    this.hooks.open(name);
  }

  private create() {
    const name = this.newName.value.trim();
    const why = nameProblem(name, this.files);
    this.problem.textContent = why;
    this.problem.hidden = !why;
    if (why) return;
    this.newName.value = "";
    this.close();
    this.hooks.create(name);
  }
}

/** What stands in the way of a step: earlier steps, or something not running. */
export function stepNotice(p: ProjectInfo, status: ProjectStatus | null, catchUp: () => void): HTMLElement | null {
  const parts: HTMLElement[] = (status?.problems ?? []).map((t) => h("p", null, t));
  const behind = p.behind[0];
  if (behind) {
    const more = p.behind.length > 1 ? ` and ${p.behind.length - 1} more` : "";
    parts.push(
      h(
        "p",
        null,
        "This step builds on ",
        h(
          "a",
          {
            href: `/learn/${behind.id}`,
            onclick: (e: Event) => {
              e.preventDefault();
              navigate(`/learn/${behind.id}`);
            },
          },
          behind.title,
        ),
        `${more}, which you have not passed yet. Do that first, or catch up to get finished code for it.`,
      ),
      h("button", { class: "btn", onclick: catchUp }, "Catch up"),
    );
  }
  return parts.length ? h("div", { class: "banner step-notice" }, ...parts) : null;
}
