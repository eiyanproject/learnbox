package workspace

import (
	"errors"
	"io/fs"
	"os"
	"path"
	"time"

	"github.com/eiyanproject/learnbox/internal/content"
)

// Compose writes a project as it stands at step l into rel: the starting
// code, everything the earlier steps brought and changed, and the files l
// brings. finished adds l's own solution.
func (m *Manager) Compose(p *content.Project, l *content.Lesson, rel string, finished bool) error {
	if err := m.copyDir(p.CodeDir(), rel); err != nil {
		return err
	}
	for _, s := range p.Before(l) {
		if err := m.applyStep(s, rel, true); err != nil {
			return err
		}
	}
	return m.applyStep(l, rel, finished)
}

func (m *Manager) applyStep(l *content.Lesson, rel string, finished bool) error {
	if err := m.copyDir(l.StarterDir(), rel); err != nil {
		return err
	}
	if !finished {
		return nil
	}
	if err := m.copyDir(l.SolutionDir(), rel); err != nil {
		return err
	}
	for _, name := range l.Remove {
		if err := m.home.RemoveAll(path.Join(rel, name)); err != nil {
			return err
		}
	}
	return nil
}

// copyDir is CopyIn for a folder a step may not have.
func (m *Manager) copyDir(src, rel string) error {
	if err := m.CopyIn(src, rel); err != nil && !os.IsNotExist(err) {
		return err
	}
	return nil
}

// Bring copies a step's new files into the learner's project. A file that is
// already there stays as it is.
func (m *Manager) Bring(l *content.Lesson, rel string) error {
	if err := m.copyMissing(l.StarterDir(), rel); err != nil && !os.IsNotExist(err) {
		return err
	}
	return nil
}

// MoveAside renames rel into the reset backups and returns where it went.
func (m *Manager) MoveAside(rel, name string) (string, error) {
	backups := path.Join(m.base, ".reset-backups")
	if err := m.MkdirAll(backups); err != nil {
		return "", err
	}
	dst := path.Join(backups, name+"-"+time.Now().Format("20060102-150405.000"))
	return dst, m.home.Rename(rel, dst)
}

// IsDir reports whether rel is a directory.
func (m *Manager) IsDir(rel string) bool {
	st, err := m.home.Stat(rel)
	return err == nil && st.IsDir()
}

// Exists reports whether there is anything at rel.
func (m *Manager) Exists(rel string) bool {
	_, err := m.home.Lstat(rel)
	return !errors.Is(err, fs.ErrNotExist)
}

// IsFile reports whether rel is a regular file, not a link to one.
func (m *Manager) IsFile(rel string) bool {
	st, err := m.home.Lstat(rel)
	return err == nil && st.Mode().IsRegular()
}

// Rename moves a path within the learner's home.
func (m *Manager) Rename(from, to string) error { return m.home.Rename(from, to) }
