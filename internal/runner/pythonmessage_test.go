package runner

import "testing"

func TestPythonMessage(t *testing.T) {
	for _, c := range []struct{ message, body, want string }{
		{"Failed: write add() first", "", "write add() first"},
		{`failed on setup with "Failed: there is no "app" yet"`, "", `there is no "app" yet`},
		{"assert 1 == 2", "    x\nE   AssertionError: expected 2\nE   assert 1 == 2", "AssertionError: expected 2\nassert 1 == 2"},
	} {
		if got := pythonMessage(&junitIssue{Message: c.message, Body: c.body}); got != c.want {
			t.Errorf("%q gave %q, want %q", c.message, got, c.want)
		}
	}
}
