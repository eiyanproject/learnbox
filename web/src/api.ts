import type { Narration } from "./listenplan";

export type Status = "" | "started" | "passed";

export interface LessonSummary {
  id: string;
  slug: string;
  title: string;
  summary: string;
  difficulty?: number;
  has_tests: boolean;
  status: Status;
  kind?: string;
}

export interface Section {
  id: string;
  title: string;
  description: string;
  lessons: LessonSummary[];
  /** Lessons that can be passed: reading-only ones are left out. */
  total: number;
  passed: number;
}

export interface Track {
  lang: string;
  title: string;
  description: string;
  /** "misc" for tracks shown apart from the programming ones. */
  group?: string;
  sections: Section[];
  total: number;
  passed: number;
}

export interface TracksResponse {
  tracks: Track[];
  last_lesson?: { id: string; title: string };
}

export interface LessonLink {
  id: string;
  title: string;
}

export interface Lesson {
  id: string;
  kind?: string;
  lang: string;
  section: string;
  slug: string;
  title: string;
  summary: string;
  html: string;
  source_html: string;
  /** The track's shared word list, "" without one. */
  words_html: string;
  track_title: string;
  section_title: string;
  files: string[];
  run: string;
  has_tests: boolean;
  /** Practice drills, each of which can be run on its own. */
  drills?: Drill[];
  /** The workspace file the drills are written in: src/drills.rs or drills.py. */
  drill_file?: string;
  hints_total: number;
  hints: string[];
  status: Status;
  attempts: number;
  /** What passing pays with no hints, and what it pays (or paid) this learner. */
  xp_full: number;
  xp: number;
  /** XP the next hint would take off; 0 once passed or out of hints. */
  hint_cost: number;
  /** Set for an arena challenge: how it stands, and the server's time. */
  arena: { now: string; challenge: ChallengeView } | null;
  /** Set for a step of a project, whose files all its steps share. */
  project: ProjectInfo | null;
  workspace: string;
  prev: LessonLink | null;
  next: LessonLink | null;
}

export interface ProjectInfo {
  name: string;
  title: string;
  step: "build" | "missing" | "bug" | "feature" | "read";
  /** Where the running app listens, 0 without one. */
  port: number;
  /** False on the public hostname, which does not lead to the app's port. */
  reachable: boolean;
  /** Earlier steps not passed yet. */
  behind: LessonLink[];
}

export interface ProjectStatus {
  files: string[];
  app_up: boolean;
  /** The program that holds the app's port, when it is known. */
  app_by: string;
  problems: string[];
}

export interface FileBody {
  name: string;
  content: string;
  mtime: number;
  missing?: boolean;
}

/** A practice drill, placed in the lesson text by a "::drill N" line. */
export interface Drill {
  n: number;
  name: string;
  /** What to write, with `code` in backticks. */
  task: string;
  /** What it practises, if the lesson says. */
  uses?: string;
}

export interface TestResult {
  name: string;
  passed: boolean;
  message?: string;
}

export interface CheckResult {
  status: "passed" | "failed" | "error" | "timeout";
  passed: boolean;
  tests: TestResult[] | null;
  output: string;
  duration_ms: number;
}

export interface CheckResponse {
  /** Null when an arena check arrives after the clock ran out. */
  result: CheckResult | null;
  status: Status;
  attempts: number;
  reward: Reward;
  // The rest is only there for an arena challenge.
  now?: string;
  challenge?: ChallengeView;
  outcome?: "" | "won" | "lost";
  challenge_xp?: number;
}

export type ChallengeState = "locked" | "ready" | "active" | "cooldown" | "won";

export interface ChallengeView {
  id: string;
  title: string;
  summary: string;
  boss: boolean;
  minutes: number;
  cooldown_minutes: number;
  xp: number;
  max_xp: number;
  state: ChallengeState;
  locks: string[];
  deadline?: string;
  cooldown_until?: string;
  wins: number;
  losses: number;
  best_seconds?: number;
  best_xp?: number;
}

export interface Ladder {
  lang: string;
  title: string;
  track_xp: number;
  challenges: ChallengeView[];
}

export interface ArenaResponse {
  now: string;
  ladders: Ladder[];
}

export interface ChallengeResponse {
  now: string;
  challenge: ChallengeView;
}

export interface Standing {
  xp: number;
  level: number;
  title: string;
  /** XP totals at which this level and the next one start. */
  level_floor: number;
  next_level: number;
}

export type BadgeFamily = "milestone" | "completion" | "style" | "calendar" | "arena" | "secret";

export interface Badge {
  id: string;
  name: string;
  description: string;
  family: BadgeFamily;
  earned: boolean;
  earned_at?: string;
  have: number;
  want: number;
}

export interface TrackXP {
  lang: string;
  title: string;
  xp: number;
  possible: number;
}

export interface Summary extends Standing {
  passed: number;
  tracks: TrackXP[];
  badges: Badge[];
}

/** What one check earned. */
export interface Reward {
  xp: number;
  level_up: boolean;
  badges: Badge[];
  standing: Standing;
}

export interface ServerStatus {
  version: string;
  tools: { python: string; rust: string };
  limits_active: boolean;
  sessions: number;
  lessons: number;
}

export interface Profile {
  id: string;
  name: string;
  created_at: string;
}

export interface ProfilesResponse {
  profiles: Profile[];
  /** Empty when several profiles exist and this browser has not picked one. */
  current: string;
}

// ---------- quiz ----------

export interface QuizStatement {
  en: string;
  ja?: string;
}

/** One item in a scene diagram; see internal/quiz/scene.go. */
export interface SceneThing {
  is: string;
  at?: number[];
  heading?: number;
  label?: string;
  label_at?: "right" | "left" | "above" | "below";
  blink?: "left" | "right";
  lights?: boolean;
  color?: "green" | "yellow" | "red";
  via?: number[][];
}

/** A scenario seen from above, on a 160 x 120 grid. */
export interface QuizScene {
  road: "straight" | "cross" | "rail" | "merge" | "expressway" | "bend";
  narrow?: boolean;
  no_sidewalk?: boolean;
  night?: boolean;
  rain?: boolean;
  things: SceneThing[];
}

export interface QuizQuestion {
  id: string;
  kind?: "scenario" | "choice";
  en: string;
  ja?: string;
  topic: string;
  /** A choice question's options, lettered A, B, ... in this order. */
  options?: string[];
  /** How many options to pick: 2 for a "choose two" question. */
  choose?: number;
  /** A picture that goes with the question, fetched from where it is hosted. */
  image?: string;
  /** A diagram of the situation, drawn here from its description. */
  scene?: QuizScene;
  statements?: QuizStatement[];
}

export interface QuizGiven {
  answer?: boolean;
  answers?: boolean[];
  /** Option indexes picked, A = 0. */
  picks?: number[];
}

export interface QuizExplanation {
  id: string;
  correct: boolean;
  answer?: boolean;
  /** A choice question's right options, A = 0. */
  key?: number[];
  why?: string;
  ref: string;
  statements?: (QuizStatement & { answer: boolean; why: string })[];
  given?: QuizGiven;
  question?: QuizQuestion;
}

/** One block of questions a mock exam draws. */
export interface ExamPart {
  kind: "tf" | "scenario" | "choice";
  count: number;
  points: number;
  from?: string;
}

export interface ExamSpec {
  id: string;
  title: string;
  minutes: number;
  pass: number;
  max: number;
  shuffle?: boolean;
  note?: string;
  draw: ExamPart[];
}

export interface ExamResult {
  exam: string;
  at: string;
  score: number;
  max: number;
  passed: boolean;
  seconds: number;
  overtime?: boolean;
  wrong?: string[];
}

export interface QuizOverview {
  track: string;
  title: string;
  description: string;
  /** "misc" for the Misc area; otherwise the track sits with the courses. */
  group?: string;
  total: number;
  mistakes: number;
  clear_after: number;
  sections: {
    id: string;
    title: string;
    topics: { id: string; title: string; summary: string; total: number; mastered: number; mistakes: number }[];
  }[];
  exams: (ExamSpec & {
    /** Parts the bank cannot fill yet, e.g. "choice 40 of 65". */
    short: string[];
    ready: boolean;
    deadline?: string;
    best?: ExamResult;
    recent: ExamResult[];
    attempts: number;
    pass_streak: number;
  })[];
}

export interface QuizTopic {
  id: string;
  title: string;
  summary: string;
  notes_html: string;
  words_html: string;
  track: string;
  track_title: string;
  group?: string;
  questions: (QuizQuestion & { mistake: boolean; right_before: boolean })[];
  prev: LessonLink | null;
  next: LessonLink | null;
}

export interface ExamStart {
  spec: ExamSpec;
  started: string;
  deadline: string;
  now: string;
  questions: QuizQuestion[];
}

/** Where a quiz lesson (lang/section/slug) is studied. */
export function quizHref(lessonID: string) {
  const [track, section, slug] = lessonID.split("/");
  return `/quiz/${track}/topic/${section}/${slug}`;
}

/** Fired when the server needs a profile picked before it can answer. */
export const CHOOSE_PROFILE = "learnbox:choose-profile";

export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
    /** The server's machine-readable reason, when it gave one. */
    public code = "",
  ) {
    super(message);
  }
}

async function call<T>(method: string, path: string, body?: unknown): Promise<T> {
  const headers: Record<string, string> = {};
  if (method !== "GET") headers["X-Learnbox"] = "1"; // required for any change, see httpapi CSRF guard
  if (body !== undefined) headers["Content-Type"] = "application/json";
  const res = await fetch(path, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const text = await res.text();
  let data: unknown = null;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    /* non-JSON error page */
  }
  if (!res.ok) {
    if (res.status === 409 && (data as { code?: string } | null)?.code === "choose_profile") {
      window.dispatchEvent(new CustomEvent(CHOOSE_PROFILE));
    }
    const msg = (data as { error?: string } | null)?.error ?? `${res.status} ${res.statusText}`;
    throw new ApiError(res.status, msg, (data as { code?: string } | null)?.code ?? "");
  }
  return data as T;
}

const L = (id: string) => `/api/lessons/${id}`;
const F = (id: string, name: string) => `${L(id)}/files/${name.split("/").map(encodeURIComponent).join("/")}`;

export const api = {
  status: () => call<ServerStatus>("GET", "/api/status"),
  tracks: () => call<TracksResponse>("GET", "/api/tracks"),
  summary: () => call<Summary>("GET", "/api/summary"),
  arena: () => call<ArenaResponse>("GET", "/api/arena"),
  startChallenge: (id: string) => call<ChallengeResponse>("POST", `${L(id)}/challenge/start`),
  forfeitChallenge: (id: string) => call<ChallengeResponse>("POST", `${L(id)}/challenge/forfeit`),
  lesson: (id: string) => call<Lesson>("GET", L(id)),
  narration: (id: string) => call<Narration>("GET", `${L(id)}/narration`),
  readFile: (id: string, name: string) => call<FileBody>("GET", F(id, name)),
  writeFile: (id: string, name: string, content: string) => call<{ mtime: number }>("PUT", F(id, name), { content }),
  /** open names a project's files the lesson itself does not list. */
  mtimes: (id: string, open: string[] = []) =>
    call<Record<string, number>>("GET", `${L(id)}/mtimes${open.length ? `?${new URLSearchParams(open.map((n) => ["open", n]))}` : ""}`),
  project: (id: string) => call<ProjectStatus>("GET", `${L(id)}/project`),
  catchUp: (id: string) => call<{ kept: string; note: string }>("POST", `${L(id)}/catch-up`),
  check: (id: string) => call<CheckResponse>("POST", `${L(id)}/check`),
  drill: (id: string, n: number) => call<{ result: CheckResult }>("POST", `${L(id)}/drills/${n}`),
  hint: (id: string) => call<{ hints: string[]; hints_total: number; xp: number; hint_cost: number }>("POST", `${L(id)}/hint`),
  reset: (id: string) => call<{ status: string; backup?: string }>("POST", `${L(id)}/reset`),
  quiz: (track: string) => call<QuizOverview>("GET", `/api/quiz/${track}`),
  quizTopic: (track: string, section: string, slug: string) => call<QuizTopic>("GET", `/api/quiz/${track}/topic/${section}/${slug}`),
  quizAnswer: (track: string, id: string, given: QuizGiven) =>
    call<{ result: QuizExplanation; topic_mastered: boolean }>("POST", `/api/quiz/${track}/answer`, { id, ...given }),
  quizMistakes: (track: string) => call<{ questions: QuizQuestion[]; clear_after: number; group?: string }>("GET", `/api/quiz/${track}/mistakes`),
  examStart: (track: string, exam: string) => call<ExamStart>("POST", `/api/quiz/${track}/exam/${exam}`),
  examSubmit: (track: string, exam: string, answers: Record<string, QuizGiven>) =>
    call<{ result: ExamResult; review: QuizExplanation[] }>("POST", `/api/quiz/${track}/exam/${exam}/submit`, { answers }),
  examAbandon: (track: string, exam: string) => call<{ status: string }>("DELETE", `/api/quiz/${track}/exam/${exam}`),
  profiles: () => call<ProfilesResponse>("GET", "/api/profiles"),
  createProfile: (name: string) => call<Profile>("POST", "/api/profiles", { name }),
  selectProfile: (id: string) => call<Profile>("POST", `/api/profiles/${encodeURIComponent(id)}/select`),
  renameProfile: (id: string, name: string) => call<Profile>("POST", `/api/profiles/${encodeURIComponent(id)}/rename`, { name }),
  deleteProfile: (id: string) => call<{ status: string; files: string }>("DELETE", `/api/profiles/${encodeURIComponent(id)}`),
};
