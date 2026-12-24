// The parts of the project page that need no browser (tested in project.test.ts).

/** The address the running app answers at: this machine, on the app's port. */
export function appUrl(loc: { hostname: string }, port: number): string {
  return `http://${loc.hostname}:${port}/`;
}

/** Files whose path has every word typed, those with a match in the name first. */
export function matchFiles(files: string[], query: string): string[] {
  const words = query.toLowerCase().split(/\s+/).filter(Boolean);
  const hits = files.filter((f) => words.every((w) => f.toLowerCase().includes(w)));
  const inName = (f: string) => words.every((w) => f.slice(f.lastIndexOf("/") + 1).toLowerCase().includes(w));
  return words.length ? [...hits.filter(inName), ...hits.filter((f) => !inName(f))] : hits;
}

/** Why a new file cannot have this name, or "" when it can. */
export function nameProblem(name: string, files: string[]): string {
  if (!name) return "Type a name, such as app/routes.py.";
  if (name.startsWith("/") || name.endsWith("/") || name.includes("\\") || name.split("/").some((p) => !p || p === "." || p === ".." || p.toLowerCase() === ".git"))
    return "Use a path inside the project, such as app/routes.py.";
  if (files.includes(name)) return `${name} already exists.`;
  return "";
}
