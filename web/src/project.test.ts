import assert from "node:assert/strict";
import { test } from "node:test";
import { appUrl, matchFiles, nameProblem } from "./projectfiles.ts";

const files = ["app/__init__.py", "app/routes.py", "app/templates/index.html", "config.py", "tests/test_routes.py"];

test("the filter puts matches in the file name first", () => {
  assert.deepEqual(matchFiles(files, "app"), ["app/__init__.py", "app/routes.py", "app/templates/index.html"]);
  assert.deepEqual(matchFiles(["routes/a.py", "app/routes.py"], "routes"), ["app/routes.py", "routes/a.py"]);
  assert.deepEqual(matchFiles(files, "test rout"), ["tests/test_routes.py"]);
  assert.deepEqual(matchFiles(files, " "), files);
  assert.deepEqual(matchFiles(files, "zzz"), []);
});

test("a new file needs a path inside the project", () => {
  assert.equal(nameProblem("app/models.py", files), "");
  assert.equal(nameProblem(".flaskenv", files), "");
  for (const bad of ["", "/x", "x/", "a//b", "../x", "a/./b", ".git/config", "a\\b"]) assert.notEqual(nameProblem(bad, files), "", bad);
  assert.match(nameProblem("config.py", files), /already exists/);
});

test("the app is opened on the same machine", () => {
  assert.equal(appUrl({ hostname: "192.168.0.116" }, 5000), "http://192.168.0.116:5000/");
  assert.equal(appUrl({ hostname: "[fd7a::1]" }, 5000), "http://[fd7a::1]:5000/");
});
