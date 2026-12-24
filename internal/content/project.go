package content

import (
	"fmt"
	"os"
	"path"
	"path/filepath"
	"slices"
	"strings"

	"gopkg.in/yaml.v3"
)

// A Project is one codebase that several lessons, its steps, work on. It
// lives beside the sections:
//
//	<lang>/_projects/<name>/project.yaml
//	<lang>/_projects/<name>/code/     the code the first step starts from
//	<lang>/_projects/<name>/checks/   test helpers every step's check gets
//
// A lesson joins with "project: <name>". Its starter/ then holds only files
// the step brings, and its solution/ the files as they are after the step.
type Project struct {
	Name  string `yaml:"-"`
	Lang  string `yaml:"-"`
	Dir   string `yaml:"-"`
	Title string `yaml:"title"`
	// Port is where the running app listens, for the Open app button.
	Port int `yaml:"port"`
	// Env is written to the project's .env file once, with {{database}}
	// replaced by the learner's own database name.
	Env      []string  `yaml:"env"`
	Database *Database `yaml:"database"`
	Steps    []*Lesson `yaml:"-"` // in order
}

// Database says when a project starts to use PostgreSQL.
type Database struct {
	From    int      `yaml:"from"`    // the order of the first step that uses it
	Migrate []string `yaml:"migrate"` // builds the tables in an empty database
}

// ProjectsFolder holds a track's projects.
const ProjectsFolder = "_projects"

var stepKinds = []string{"build", "missing", "bug", "feature", "read"}

func (p *Project) CodeDir() string   { return filepath.Join(p.Dir, "code") }
func (p *Project) ChecksDir() string { return filepath.Join(p.Dir, "checks") }

// Before returns the steps that come before l.
func (p *Project) Before(l *Lesson) []*Lesson {
	if i := slices.Index(p.Steps, l); i > 0 {
		return p.Steps[:i]
	}
	return nil
}

// UsesDatabase reports whether the project has its database by step l.
func (p *Project) UsesDatabase(l *Lesson) bool {
	return p.Database != nil && l.Order >= p.Database.From
}

// Project returns the project l is a step of, or nil.
func (lib *Library) Project(l *Lesson) *Project {
	if l == nil || l.Project == "" {
		return nil
	}
	return lib.projects[l.Lang+"/"+l.Project]
}

// ProjectByName returns a track's project, or nil.
func (lib *Library) ProjectByName(lang, name string) *Project { return lib.projects[lang+"/"+name] }

// CleanName reports whether name is a plain relative path inside a project:
// no way out of the folder and nothing of Git's own.
func CleanName(name string) bool {
	if name == "" || len(name) > 200 || path.IsAbs(name) || path.Clean(name) != name || strings.ContainsAny(name, "\\\x00\n\r") {
		return false
	}
	for _, part := range strings.Split(name, "/") {
		if part == ".." || part == "." || strings.EqualFold(part, ".git") {
			return false
		}
	}
	return true
}

// linkProjects attaches every step to its project once the lessons are
// loaded and sorted.
func (lib *Library) linkProjects(roots []string) error {
	lib.projects = map[string]*Project{}
	for _, t := range lib.Tracks {
		for _, sec := range t.Sections {
			for _, l := range sec.Lessons {
				if l.Project == "" {
					if l.Step != "" || len(l.Remove) > 0 {
						return fmt.Errorf("%s: step: and remove: only work in a lesson with a project", l.ID())
					}
					continue
				}
				if !slices.Contains(stepKinds, l.Step) {
					return fmt.Errorf("%s: step: must be one of %s, not %q", l.ID(), strings.Join(stepKinds, ", "), l.Step)
				}
				for _, name := range append(slices.Clone(l.Remove), l.Files...) {
					if !CleanName(name) {
						return fmt.Errorf("%s: bad file name %q", l.ID(), name)
					}
				}
				p, err := lib.loadProject(roots, l)
				if err != nil {
					return err
				}
				if n := len(p.Steps); n > 0 && p.Steps[n-1].Order >= l.Order {
					return fmt.Errorf("%s: its order must be after %s", l.ID(), p.Steps[n-1].ID())
				}
				p.Steps = append(p.Steps, l)
			}
		}
	}
	return nil
}

func (lib *Library) loadProject(roots []string, l *Lesson) (*Project, error) {
	key := l.Lang + "/" + l.Project
	if p := lib.projects[key]; p != nil {
		return p, nil
	}
	if !CleanName(l.Project) || strings.Contains(l.Project, "/") {
		return nil, fmt.Errorf("%s: bad project name %q", l.ID(), l.Project)
	}
	for _, root := range roots {
		dir := filepath.Join(root, l.Lang, ProjectsFolder, l.Project)
		raw, err := os.ReadFile(filepath.Join(dir, "project.yaml"))
		if os.IsNotExist(err) {
			continue
		}
		if err != nil {
			return nil, err
		}
		p := &Project{Name: l.Project, Lang: l.Lang, Dir: dir}
		if err := yaml.Unmarshal(raw, p); err != nil {
			return nil, fmt.Errorf("%s/project.yaml: %w", dir, err)
		}
		if p.Title == "" {
			return nil, fmt.Errorf("%s/project.yaml: title is required", dir)
		}
		lib.projects[key] = p
		return p, nil
	}
	return nil, fmt.Errorf("%s: no project %q in %s", l.ID(), l.Project, ProjectsFolder)
}
