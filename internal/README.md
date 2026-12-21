# internal/

Go packages of the server.

| Package | Responsibility |
|---|---|
| `httpapi` | HTTP and WebSocket routes: lessons, terminal, quizzes, arena, profiles, Listen |
| `content` | Loads tracks, sections and lessons from `content/` |
| `workspace` | Each learner's lesson files: create, reset (with backup) |
| `runner` | **Check**: runs a lesson's hidden tests and reads the results per test |
| `sandbox` | Runs learner code as an unprivileged user inside a cgroup with memory/CPU/process limits |
| `term` | Terminal sessions in a PTY that survive page changes |
| `quiz` | Question banks, scenes and timed mock exams |
| `game` | XP, levels, badges and the arena |
| `progress`, `profiles` | Per-profile progress and the profile list |
| `exercism` | Imports Exercism practice exercises |
| `tts` | Client for the text-to-speech service |
| `access` | Verifies the Cloudflare Access token on the public hostname |
