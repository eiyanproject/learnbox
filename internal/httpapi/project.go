package httpapi

import (
	"context"
	"net/http"

	"github.com/eiyanproject/learnbox/internal/content"
	"github.com/eiyanproject/learnbox/internal/profiles"
	"github.com/eiyanproject/learnbox/internal/progress"
	"github.com/eiyanproject/learnbox/internal/project"
)

// openLesson makes sure the lesson's files are there and returns their folder.
func (s *Server) openLesson(ctx context.Context, v *viewer, l *content.Lesson) (string, error) {
	if c := s.projectCopy(v, l); c != nil {
		return c.Dir(), c.Open(ctx, l)
	}
	return v.WS.Ensure(l)
}

func (s *Server) projectCopy(v *viewer, l *content.Lesson) *project.Copy {
	if l.Project == "" || s.Projects == nil {
		return nil
	}
	profile := v.ID
	if profile == profiles.DefaultID {
		profile = ""
	}
	return s.Projects.For(v.WS, l, profile)
}

// projectSession names the shell all steps of a project share.
func projectSession(p *content.Project) string { return "project/" + p.Lang + "/" + p.Name }

// projectView is what the lesson page needs to know about a step's project;
// nil for an ordinary lesson.
func (s *Server) projectView(r *http.Request, v *viewer, l *content.Lesson) any {
	p := s.Lib.Project(l)
	if p == nil {
		return nil
	}
	// The app is reached at this machine's own address, which a public
	// hostname behind Cloudflare Access does not lead to.
	return map[string]any{
		"name": p.Name, "title": p.Title, "step": l.Step, "port": p.Port,
		"reachable": !s.accessHosts[hostOnly(r.Host)],
		"behind":    s.behind(v, p, l),
	}
}

// behind lists the steps before l that are not passed yet.
func (s *Server) behind(v *viewer, p *content.Project, l *content.Lesson) []map[string]string {
	prog, _ := v.Progress.All()
	out := []map[string]string{}
	for _, b := range p.Before(l) {
		if !b.ReadOnly() && prog[b.ID()].Status != progress.Passed {
			out = append(out, map[string]string{"id": b.ID(), "title": b.Title})
		}
	}
	return out
}

// projectStatus lists the project's files and says whether what it needs is
// running.
func (s *Server) projectStatus(w http.ResponseWriter, r *http.Request) {
	l, _, c := s.projectFrom(w, r)
	if c == nil {
		return
	}
	problems := []string{}
	if _, err := s.Sandbox.ProjectTool(c.Name, "python"); err != nil {
		problems = append(problems, err.Error())
	}
	if c.UsesDatabase(l) && !project.PostgresUp() {
		problems = append(problems, "PostgreSQL is not running. On the machine, as root: systemctl restart postgresql")
	}
	files, err := c.Files(r.Context())
	if err != nil {
		files = []string{}
		problems = append(problems, err.Error())
	}
	up, by := c.Listening(r.Context())
	writeJSON(w, http.StatusOK, map[string]any{
		"files": files, "app_up": up, "app_by": by, "problems": problems,
	})
}

func (s *Server) catchUp(w http.ResponseWriter, r *http.Request) {
	l, v, c := s.projectFrom(w, r)
	if c == nil {
		return
	}
	if err := s.diskHeadroom(); err != nil {
		s.errs.WithLabelValues("disk_full").Inc()
		writeErr(w, http.StatusInsufficientStorage, err.Error())
		return
	}
	// The app may be running in the project's shell, with the database open.
	s.Terms.Kill(v.sessionKey(projectSession(c.Project)))
	kept, note, err := c.CatchUp(r.Context(), l)
	if err != nil {
		s.fail(w, "project", err)
		return
	}
	writeJSON(w, http.StatusOK, map[string]string{"kept": kept, "note": note})
}

func (s *Server) projectFrom(w http.ResponseWriter, r *http.Request) (*content.Lesson, *viewer, *project.Copy) {
	l := s.lessonFrom(w, r)
	if l == nil {
		return nil, nil, nil
	}
	v := s.who(w, r)
	if v == nil {
		return nil, nil, nil
	}
	c := s.projectCopy(v, l)
	if c == nil {
		writeErr(w, http.StatusNotFound, "this lesson is not part of a project")
		return nil, nil, nil
	}
	return l, v, c
}

// openNames reads the other project files the editor has open, sent as
// ?open=name, so changes made to them in the terminal show up too.
func openNames(r *http.Request, l *content.Lesson) []string {
	if l.Project == "" {
		return nil
	}
	names := r.URL.Query()["open"]
	return names[:min(len(names), 50)]
}
