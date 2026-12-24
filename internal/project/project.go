// Package project looks after the learner's copy of a project: one Git
// repository that all the project's steps share.
//
// Opening a step for the first time adds the files it brings and never
// overwrites one. Catching up replaces the project with a finished version of
// everything before a step; the learner's version stays on a branch.
//
// Git and PostgreSQL's tools run as the learner, through the sandbox.
package project

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io/fs"
	"log/slog"
	"net"
	"os/exec"
	"path"
	"path/filepath"
	"regexp"
	"slices"
	"strings"
	"sync"
	"time"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/sandbox"
	"github.com/eiyanproject/learnbox/internal/workspace"
)

// PostgresDir is where Debian's PostgreSQL puts its socket.
const PostgresDir = "/run/postgresql"

const maxFiles = 3000

type Service struct {
	sb  *sandbox.Sandbox
	lib *content.Library
	log *slog.Logger
	mu  sync.Mutex // one change to a project at a time: the page and its terminal open together
}

func New(sb *sandbox.Sandbox, lib *content.Library, log *slog.Logger) *Service {
	return &Service{sb: sb, lib: lib, log: log}
}

// Copy is one learner's copy of a project.
type Copy struct {
	*content.Project
	svc *Service
	ws  *workspace.Manager
	rel string // relative to the learner's home
	dir string
	db  string
}

// For returns the copy step l works on. profile is "" for the first profile.
func (s *Service) For(ws *workspace.Manager, l *content.Lesson, profile string) *Copy {
	p := s.lib.Project(l)
	if p == nil {
		return nil
	}
	return &Copy{Project: p, svc: s, ws: ws, rel: ws.Rel(l), dir: ws.Dir(l), db: databaseName(p.Name, profile)}
}

var notWord = regexp.MustCompile(`[^a-z0-9]+`)

func databaseName(project, profile string) string {
	name := project
	if profile != "" {
		name += "_" + profile
	}
	name = notWord.ReplaceAllString(strings.ToLower(name), "_")
	return name[:min(len(name), 40)]
}

func (c *Copy) Dir() string      { return c.dir }
func (c *Copy) Database() string { return c.db }

// Open makes sure the project is there, and on a step's first visit adds the
// files that step brings.
func (c *Copy) Open(ctx context.Context, l *content.Lesson) error {
	c.svc.mu.Lock()
	defer c.svc.mu.Unlock()
	ctx, cancel := context.WithTimeout(ctx, 30*time.Second)
	defer cancel()

	started := c.started()
	if !c.ws.IsDir(c.rel) {
		if err := c.create(ctx, c.Steps[0], "Start of "+c.Title); err != nil {
			return err
		}
		started = []string{c.Steps[0].Slug}
	}
	if !slices.Contains(started, l.Slug) {
		before := c.newFiles(l)
		if err := c.ws.Bring(l, c.rel); err != nil {
			return err
		}
		if len(before) > 0 {
			// Only these files, whatever else the learner has going on. A
			// repository in the middle of a merge refuses: they then show up
			// as new files, which is fine too.
			msg := "Files for step: " + l.Title
			if _, err := c.git(ctx, append([]string{"add", "--"}, before...)...); err == nil {
				_, _ = c.git(ctx, append([]string{"commit", "-q", "--no-verify", "-m", msg, "--"}, before...)...)
			}
		}
		started = append(started, l.Slug)
	}
	if err := c.writeEnv(l); err != nil {
		return err
	}
	return c.setStarted(started)
}

// CatchUp puts the project where step l starts. It returns the branch, or the
// folder, that holds the learner's version, and a note when the database could
// not be made ready.
func (c *Copy) CatchUp(ctx context.Context, l *content.Lesson) (kept, note string, err error) {
	c.svc.mu.Lock()
	defer c.svc.mu.Unlock()
	ctx, cancel := context.WithTimeout(ctx, 90*time.Second)
	defer cancel()

	if c.ws.IsDir(c.rel) {
		if kept, err = c.setAside(ctx, l); err != nil {
			// A repository Git cannot work with must not leave the learner
			// stuck: the whole folder moves away instead.
			c.svc.log.Warn("project moved aside", "project", c.Name, "err", err.Error())
			moved, err := c.ws.MoveAside(c.rel, c.Lang+"-"+c.Name)
			if err != nil {
				return "", "", err
			}
			kept = "~/" + moved
		}
	}
	msg := "Caught up to: " + l.Title
	if c.ws.IsDir(c.rel) {
		if err := c.ws.Compose(c.Project, l, c.rel, false); err != nil {
			return kept, "", err
		}
		if err := c.commitAll(ctx, msg); err != nil {
			return kept, "", err
		}
	} else if err := c.create(ctx, l, msg); err != nil {
		return kept, "", err
	}
	if err := c.writeEnv(l); err != nil {
		return kept, "", err
	}
	started := []string{l.Slug}
	for _, s := range c.Before(l) {
		started = append(started, s.Slug)
	}
	if err := c.setStarted(started); err != nil {
		return kept, "", err
	}
	if c.UsesDatabase(l) {
		if err := c.freshDatabase(ctx, l); err != nil {
			note = "The code is ready, but the database is not: " + err.Error()
		}
	}
	return kept, note, nil
}

// create writes the project as it is at the start of step l, as a repository
// with one commit.
func (c *Copy) create(ctx context.Context, l *content.Lesson, msg string) error {
	tmp := c.rel + ".creating"
	if err := c.ws.RemoveAll(tmp); err != nil {
		return err
	}
	if err := c.ws.MkdirAll(tmp); err != nil {
		return err
	}
	if err := c.ws.Compose(c.Project, l, tmp, false); err != nil {
		return err
	}
	if err := c.ws.Rename(tmp, c.rel); err != nil {
		return err
	}
	if _, err := c.git(ctx, "init", "-q", "-b", "main"); err != nil {
		return err
	}
	return c.commitAll(ctx, msg)
}

// setAside commits everything the learner has, puts a branch on it, and
// removes the project's files from the folder. Files Git ignores stay.
func (c *Copy) setAside(ctx context.Context, l *content.Lesson) (string, error) {
	// Without a .git of its own, Git would look for one in the folders above.
	if !c.ws.IsDir(path.Join(c.rel, ".git")) {
		return "", errors.New("the project is not a Git repository any more")
	}
	if err := c.commitAll(ctx, "Before catching up to: "+l.Title); err != nil {
		return "", err
	}
	branch := "backup/" + l.Slug + "-" + time.Now().Format("20060102-150405")
	if _, err := c.git(ctx, "branch", "-f", branch); err != nil {
		return "", err
	}
	// Python's caches keep folders alive that have no code any more, and an
	// "app" folder with nothing in it can still be imported. The caches go, then
	// the empty folders; everything else that is ignored (.env, logs) stays. This
	// comes before "rm", which takes .gitignore away.
	if _, err := c.git(ctx, "clean", "-fdXq", "--", ":(glob)**/__pycache__/**"); err != nil {
		return "", err
	}
	if _, err := c.git(ctx, "clean", "-fdq"); err != nil {
		return "", err
	}
	_, err := c.git(ctx, "rm", "-rqf", "--ignore-unmatch", ".")
	return branch, err
}

func (c *Copy) commitAll(ctx context.Context, msg string) error {
	if _, err := c.git(ctx, "add", "-A"); err != nil {
		return err
	}
	_, err := c.git(ctx, "commit", "-q", "--no-verify", "--allow-empty", "-m", msg)
	return err
}

// git runs Git in the project. A name and address are given only here, so the
// learner still sets their own.
func (c *Copy) git(ctx context.Context, args ...string) (string, error) {
	fixed := []string{
		"-c", "user.name=learnbox", "-c", "user.email=learnbox@localhost",
		"-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "-c", "gc.auto=0",
	}
	return c.svc.sb.Output(ctx, c.dir, []string{"GIT_TERMINAL_PROMPT=0", "GIT_EDITOR=true"}, "git", append(fixed, args...)...)
}

// newFiles lists the files step l would add.
func (c *Copy) newFiles(l *content.Lesson) []string {
	var out []string
	_ = filepath.WalkDir(l.StarterDir(), func(p string, d fs.DirEntry, err error) error {
		if err != nil || d.IsDir() {
			return nil
		}
		sub, _ := filepath.Rel(l.StarterDir(), p)
		if name := filepath.ToSlash(sub); !c.ws.Exists(path.Join(c.rel, name)) {
			out = append(out, name)
		}
		return nil
	})
	return out
}

// Files lists the project's files the way Git sees them: what it tracks and
// what is new, without what .gitignore hides.
func (c *Copy) Files(ctx context.Context) ([]string, error) {
	ctx, cancel := context.WithTimeout(ctx, 10*time.Second)
	defer cancel()
	if !c.ws.IsDir(path.Join(c.rel, ".git")) {
		return nil, errors.New("the project is not a Git repository any more; Catch up makes a new one")
	}
	out, err := c.git(ctx, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
	if err != nil {
		return nil, err
	}
	files := []string{}
	for _, name := range strings.Split(out, "\x00") {
		if content.CleanName(name) && c.ws.IsFile(path.Join(c.rel, name)) {
			files = append(files, name)
		}
		if len(files) == maxFiles {
			break
		}
	}
	slices.Sort(files)
	return slices.Compact(files), nil
}

// ---------- settings and database ----------

func (c *Copy) writeEnv(l *content.Lesson) error {
	name := path.Join(c.rel, ".env")
	if len(c.Env) == 0 || (c.Project.Database != nil && !c.UsesDatabase(l)) || c.ws.Exists(name) {
		return nil
	}
	text := strings.ReplaceAll(strings.Join(c.Env, "\n")+"\n", "{{database}}", c.db)
	return c.ws.WriteFileRel(name, []byte(text))
}

// freshDatabase gives the project an empty database with the tables the code
// expects: the learner's own migrations are not the ones in the finished code.
// The previous database is kept once, as <name>_before.
func (c *Copy) freshDatabase(ctx context.Context, l *content.Lesson) error {
	if !PostgresUp() {
		return errors.New("PostgreSQL is not running")
	}
	psql := func(sql string) (string, error) {
		return c.svc.sb.Output(ctx, c.dir, nil, "psql", "-h", PostgresDir, "-d", "postgres", "-v", "ON_ERROR_STOP=1", "-qAtc", sql)
	}
	// db is letters, digits and underscores only (databaseName).
	have, err := psql(fmt.Sprintf(`SELECT 1 FROM pg_database WHERE datname = '%s'`, c.db))
	if err != nil {
		return err
	}
	if strings.TrimSpace(have) == "1" {
		for _, sql := range []string{
			fmt.Sprintf(`DROP DATABASE IF EXISTS "%s_before" WITH (FORCE)`, c.db),
			fmt.Sprintf(`SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '%s'`, c.db),
			fmt.Sprintf(`ALTER DATABASE "%s" RENAME TO "%s_before"`, c.db, c.db),
		} {
			if _, err := psql(sql); err != nil {
				return err
			}
		}
	}
	if l.Order == c.Project.Database.From {
		return nil // creating it is part of this step
	}
	if _, err := psql(fmt.Sprintf(`CREATE DATABASE "%s"`, c.db)); err != nil {
		return err
	}
	if m := c.Project.Database.Migrate; len(m) > 0 {
		tool, err := c.svc.sb.ProjectTool(c.Name, m[0])
		if err != nil {
			return err
		}
		if _, err := c.svc.sb.Output(ctx, c.dir, c.svc.sb.ProjectEnv(c.Name), tool, m[1:]...); err != nil {
			return err
		}
	}
	return nil
}

// PostgresUp reports whether PostgreSQL answers on its socket.
func PostgresUp() bool {
	conn, err := net.DialTimeout("unix", PostgresDir+"/.s.PGSQL.5432", time.Second)
	if err != nil {
		return false
	}
	conn.Close()
	return true
}

var ssUser = regexp.MustCompile(`\(\("([^"]+)",pid=(\d+)`)

// Listening reports whether something answers on the app's port, and which
// program it is.
func (c *Copy) Listening(ctx context.Context) (up bool, by string) {
	if c.Port == 0 {
		return false, ""
	}
	conn, err := net.DialTimeout("tcp", fmt.Sprintf("127.0.0.1:%d", c.Port), 500*time.Millisecond)
	if err != nil {
		return false, ""
	}
	conn.Close()
	ctx, cancel := context.WithTimeout(ctx, 2*time.Second)
	defer cancel()
	// ss is the system's own tool, not the learner's: as root it can name the
	// program behind the port.
	out, _ := exec.CommandContext(ctx, "/usr/bin/ss", "-Hltnp", fmt.Sprintf("sport = :%d", c.Port)).Output() // nosemgrep: go.lang.security.audit.dangerous-exec-command.dangerous-exec-command -- fixed program, the only argument is a number
	if m := ssUser.FindStringSubmatch(string(out)); m != nil {
		by = fmt.Sprintf("%s, process %s", m[1], m[2])
	}
	return true, by
}

// ---------- which steps have been opened ----------

// The record sits beside the project, not in it: the learner's files, their
// Git status included, hold nothing of learnbox's.
func (c *Copy) recordRel() string { return path.Join(path.Dir(c.rel), "."+c.Name+".json") }

type record struct {
	Started []string `json:"started"`
}

func (c *Copy) started() []string {
	var r record
	if raw, err := c.ws.ReadFileRel(c.recordRel()); err == nil {
		_ = json.Unmarshal(raw, &r)
	}
	return r.Started
}

func (c *Copy) setStarted(slugs []string) error {
	slices.Sort(slugs)
	raw, err := json.Marshal(record{Started: slices.Compact(slugs)})
	if err != nil {
		return err
	}
	return c.ws.WriteFileRel(c.recordRel(), raw)
}
