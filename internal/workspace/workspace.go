// Package workspace manages the learner's editable copy of each lesson under
// ~/learn/<lang>/<section>/<slug>, or ~/profiles/<id>/learn/... for a profile
// other than the first (see For).
//
// The service runs as root but everything here lives in a directory the
// learner owns, so a symlink planted there (say ~/learn/python -> /etc) must
// not turn a save into a root write elsewhere. All access goes through an
// os.Root anchored at the learner's home, which refuses any path that
// resolves outside it.
package workspace

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
	"path"
	"path/filepath"
	"slices"
	"strings"
	"syscall"
	"time"
	"unicode/utf8"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/sandbox"
)

var (
	ErrNotAllowed = errors.New("file is not part of this lesson")
	ErrNotText    = errors.New("only text files up to 1 MB open in the editor")
)

const maxProjectFile = 1 << 20

type Manager struct {
	home *os.Root
	sb   *sandbox.Sandbox
	base string // where lesson workspaces live, relative to the learner's home
}

func New(sb *sandbox.Sandbox) (*Manager, error) {
	home, err := os.OpenRoot(sb.Home)
	if err != nil {
		return nil, err
	}
	return &Manager{home: home, sb: sb, base: "learn"}, nil
}

// For returns a view of the same home whose lesson workspaces live under base
// instead of "learn", so each profile edits its own copy of every lesson.
// base is chosen by the server, never taken from a request.
func (m *Manager) For(base string) *Manager {
	c := *m
	c.base = base
	return &c
}

// Rel is the workspace path relative to the learner's home. All steps of a
// project share one.
func (m *Manager) Rel(l *content.Lesson) string {
	if l.Project != "" {
		return path.Join(m.base, l.Lang, l.Project)
	}
	return path.Join(m.base, l.Lang, l.Section, l.Slug)
}

// Dir is the absolute workspace path, for use as a process working directory.
func (m *Manager) Dir(l *content.Lesson) string {
	return filepath.Join(m.sb.Home, filepath.FromSlash(m.Rel(l)))
}

// Ensure creates the workspace from the starter files the first time a lesson
// is opened. Existing workspaces keep every file as the learner left it; only
// starter files the workspace does not have yet (added to the lesson since,
// such as drills) are copied in.
func (m *Manager) Ensure(l *content.Lesson) (string, error) {
	if l.Project != "" {
		return "", fmt.Errorf("%s is a project step: open it with package project", l.ID())
	}
	rel := m.Rel(l)
	if _, err := m.home.Stat(rel); err == nil {
		if err := m.retireStaleDrills(l, rel); err != nil {
			return "", err
		}
		if err := m.copyMissing(l.StarterDir(), rel); err != nil && !os.IsNotExist(err) {
			return "", err
		}
		return m.Dir(l), nil
	}
	if err := m.MkdirAll(path.Dir(rel)); err != nil {
		return "", err
	}
	tmp := rel + ".creating"
	if err := m.home.RemoveAll(tmp); err != nil {
		return "", err
	}
	if err := m.MkdirAll(tmp); err != nil {
		return "", err
	}
	if err := m.CopyIn(l.StarterDir(), tmp); err != nil && !os.IsNotExist(err) {
		return "", err
	}
	return m.Dir(l), m.home.Rename(tmp, rel)
}

// retireStaleDrills moves the learner's drill file (src/drills.rs or
// drills.py) to the same name plus .old when the lesson's drills have
// changed since it was copied (renumbered, added, removed), so copyMissing
// brings in the new starter. The old file is kept, never deleted; an earlier
// .old is replaced.
func (m *Manager) retireStaleDrills(l *content.Lesson, rel string) error {
	if len(l.Drills) == 0 || l.DrillFile == "" {
		return nil
	}
	starter, err := os.ReadFile(filepath.Join(l.StarterDir(), filepath.FromSlash(l.DrillFile)))
	if err != nil {
		return nil
	}
	cur := path.Join(rel, l.DrillFile)
	learner, err := m.home.ReadFile(cur)
	if err != nil || !content.DrillsStale(l.Lang, learner, starter) {
		return nil
	}
	return m.home.Rename(cur, cur+".old")
}

// Reset moves the current workspace aside (not deleted: a reset is one
// misclick away) and recreates it from the starter files.
func (m *Manager) Reset(l *content.Lesson) (backup string, err error) {
	rel := m.Rel(l)
	if _, err := m.home.Stat(rel); err == nil {
		backups := path.Join(m.base, ".reset-backups")
		if err := m.MkdirAll(backups); err != nil {
			return "", err
		}
		backup = path.Join(backups,
			fmt.Sprintf("%s-%s-%s-%s", l.Lang, l.Section, l.Slug, time.Now().Format("20060102-150405")))
		if err := m.home.Rename(rel, backup); err != nil {
			return "", err
		}
	}
	_, err = m.Ensure(l)
	return backup, err
}

type File struct {
	Name    string `json:"name"`
	Content string `json:"content"`
	MTime   int64  `json:"mtime"` // unix ms
	Missing bool   `json:"missing,omitempty"`
}

func (m *Manager) file(l *content.Lesson, name string) (string, error) {
	if l.Project != "" {
		// Any file of the project opens, not only the ones the step names.
		if !content.CleanName(name) {
			return "", ErrNotAllowed
		}
		return path.Join(m.Rel(l), name), nil
	}
	if !slices.Contains(l.Files, name) {
		return "", ErrNotAllowed
	}
	return path.Join(m.Rel(l), name), nil
}

func (m *Manager) Read(l *content.Lesson, name string) (File, error) {
	rel, err := m.file(l, name)
	if err != nil {
		return File{}, err
	}
	st, err := m.home.Stat(rel)
	if errors.Is(err, fs.ErrNotExist) {
		return File{Name: name, Missing: true}, nil
	}
	if err != nil {
		return File{}, err
	}
	if l.Project != "" && (!st.Mode().IsRegular() || st.Size() > maxProjectFile) {
		return File{}, ErrNotText
	}
	raw, err := m.home.ReadFile(rel)
	if err != nil {
		return File{}, err
	}
	if l.Project != "" && !utf8.Valid(raw) {
		return File{}, ErrNotText
	}
	return File{Name: name, Content: string(raw), MTime: st.ModTime().UnixMilli()}, nil
}

// MTimes reports when each of the lesson's files last changed, and each of
// also: the other files of a project the editor has open.
func (m *Manager) MTimes(l *content.Lesson, also ...string) map[string]int64 {
	out := map[string]int64{}
	for _, name := range append(slices.Clone(l.Files), also...) {
		rel, err := m.file(l, name)
		if err != nil {
			continue
		}
		out[name] = 0
		if st, err := m.home.Stat(rel); err == nil {
			out[name] = st.ModTime().UnixMilli()
		}
	}
	return out
}

// Write replaces a file atomically, keeping it owned by the learner.
func (m *Manager) Write(l *content.Lesson, name, body string) (int64, error) {
	rel, err := m.file(l, name)
	if err != nil {
		return 0, err
	}
	if err := m.MkdirAll(path.Dir(rel)); err != nil {
		return 0, err
	}
	tmp := rel + ".learnbox-tmp"
	if err := m.writeFile(tmp, []byte(body)); err != nil {
		return 0, err
	}
	if err := m.home.Rename(tmp, rel); err != nil {
		_ = m.home.Remove(tmp)
		return 0, err
	}
	st, err := m.home.Stat(rel)
	if err != nil {
		return 0, err
	}
	return st.ModTime().UnixMilli(), nil
}

// MkdirAll creates rel (relative to home) and any missing parents, each owned
// by the learner.
func (m *Manager) MkdirAll(rel string) error {
	if rel == "." || rel == "" {
		return nil
	}
	if st, err := m.home.Stat(rel); err == nil {
		if !st.IsDir() {
			return fmt.Errorf("%s exists and is not a directory", rel)
		}
		return nil
	}
	if err := m.MkdirAll(path.Dir(rel)); err != nil {
		return err
	}
	if err := m.home.Mkdir(rel, 0o755); err != nil && !errors.Is(err, fs.ErrExist) {
		return err
	}
	return m.chown(rel)
}

// ReadFileRel reads a file relative to the learner's home.
func (m *Manager) ReadFileRel(rel string) ([]byte, error) { return m.home.ReadFile(rel) }

// RemoveAll removes rel (relative to home).
func (m *Manager) RemoveAll(rel string) error { return m.home.RemoveAll(rel) }

// CopyIn copies a directory tree from outside the learner's home (lesson
// starter or test files) to rel inside it.
func (m *Manager) CopyIn(src, rel string) error {
	if _, err := os.Stat(src); err != nil {
		return err
	}
	return filepath.WalkDir(src, func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		sub, _ := filepath.Rel(src, p)
		target := path.Join(rel, filepath.ToSlash(sub))
		if d.IsDir() {
			return m.MkdirAll(target)
		}
		if !d.Type().IsRegular() {
			return nil
		}
		raw, err := os.ReadFile(p)
		if err != nil {
			return err
		}
		return m.writeFile(target, raw)
	})
}

// copyMissing is CopyIn for files rel does not already have: nothing the
// learner has is overwritten.
func (m *Manager) copyMissing(src, rel string) error {
	if _, err := os.Stat(src); err != nil {
		return err
	}
	return filepath.WalkDir(src, func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		sub, _ := filepath.Rel(src, p)
		target := path.Join(rel, filepath.ToSlash(sub))
		if _, err := m.home.Lstat(target); err == nil {
			return nil
		}
		if d.IsDir() {
			return m.MkdirAll(target)
		}
		if !d.Type().IsRegular() {
			return nil
		}
		raw, err := os.ReadFile(p)
		if err != nil {
			return err
		}
		return m.writeFile(target, raw)
	})
}

// CopyWithin copies a tree from one place in the learner's home to another,
// skipping build output. Symlinks are not followed.
func (m *Manager) CopyWithin(srcRel, dstRel string) error {
	return fs.WalkDir(m.home.FS(), srcRel, func(p string, d fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		sub := p[len(srcRel):]
		target := dstRel + sub
		if d.IsDir() {
			if name := d.Name(); p != srcRel && (name == "target" || name == ".git" || name == "__pycache__" || name == ".pytest_cache") {
				return fs.SkipDir
			}
			return m.MkdirAll(target)
		}
		if !d.Type().IsRegular() {
			return nil
		}
		raw, err := m.home.ReadFile(p)
		if err != nil {
			return err
		}
		return m.writeFile(target, raw)
	})
}

// WriteFileRel writes one file at a path relative to the learner's home,
// through the same os.Root as everything else here. `learnbox verify` uses it
// to drop generated files into its scratch workspace.
func (m *Manager) WriteFileRel(rel string, data []byte) error { return m.writeFile(rel, data) }

func (m *Manager) writeFile(rel string, data []byte) error {
	_ = m.home.Remove(rel) // never write through an existing symlink or hard link
	f, err := m.home.OpenFile(rel, os.O_CREATE|os.O_EXCL|os.O_WRONLY, 0o644)
	if err != nil {
		return err
	}
	if _, err := f.Write(data); err != nil {
		f.Close()
		return err
	}
	if err := f.Close(); err != nil {
		return err
	}
	return m.chown(rel)
}

func (m *Manager) chown(rel string) error {
	if os.Geteuid() != 0 {
		return nil
	}
	return m.home.Lchown(rel, m.sb.UID, m.sb.GID)
}

// FreeBytes reports the space left on the filesystem holding the learner's
// home. A workspace that fills the disk does not fail loudly: writes start
// failing everywhere at once, including the progress file, so the service
// checks this before starting anything new rather than after.
func (m *Manager) FreeBytes() (int64, error) {
	var st syscall.Statfs_t
	if err := syscall.Statfs(m.sb.Home, &st); err != nil {
		return 0, err
	}
	return int64(st.Bavail) * int64(st.Bsize), nil
}

// ListRel returns the names of files directly inside rel whose name ends with
// suffix. Used by the Java checker, which has to hand javac an explicit file
// list: the runner starts processes directly rather than through a shell, so
// there is nothing to expand a "*.java" glob.
func (m *Manager) ListRel(rel, suffix string) ([]string, error) {
	entries, err := fs.ReadDir(m.home.FS(), rel)
	if err != nil {
		return nil, err
	}
	var names []string
	for _, e := range entries {
		if !e.IsDir() && strings.HasSuffix(e.Name(), suffix) {
			names = append(names, e.Name())
		}
	}
	slices.Sort(names)
	return names, nil
}
