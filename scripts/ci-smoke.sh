#!/usr/bin/env bash
# Starts a built learnbox the way the box runs it (a learner user, Python,
# the built web pages) and runs scripts/smoke.sh against it. For CI (the
# smoke job in .github/workflows/ci.yml, which builds on the runner first)
# and locally:
#
#   (cd web && npm ci && npm run build)
#   CGO_ENABLED=0 go build -o learnbox-ci ./cmd/learnbox
#   docker run --rm -v "$PWD:/w" python:3-alpine sh -c 'apk add -q bash curl && bash /w/scripts/ci-smoke.sh'
#
# Needs root (it adds the learner user); run it only in a throwaway container.
# python:3-alpine keeps the image small: the CI box's disk is shared.
set -euo pipefail

[[ $(id -u) -eq 0 ]] || { echo "ci-smoke.sh: run as root in a throwaway container" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)

[[ -f "$root/web/dist/index.html" ]] || { echo "ci-smoke.sh: build the web pages first (web/dist)" >&2; exit 2; }
[[ -x "$root/learnbox-ci" ]] || { echo "ci-smoke.sh: build the binary first (learnbox-ci)" >&2; exit 2; }

echo "==> learner user, python"
command -v python3 >/dev/null || { echo "ci-smoke.sh: no python3 in this image" >&2; exit 2; }
command -v python >/dev/null || ln -s "$(command -v python3)" /usr/local/bin/python
if ! id learner >/dev/null 2>&1; then
  if command -v useradd >/dev/null; then useradd -m learner; else adduser -D learner; fi
fi
cp "$root/learnbox-ci" "$work/learnbox"

echo "==> start"
mkdir -p "$work/data"
LEARNBOX_DATA="$work/data" LEARNBOX_CONTENT="$root/content" LEARNBOX_WEB="$root/web/dist" \
  LEARNBOX_PYLIB="$root/lib" LEARNBOX_ADDR=127.0.0.1:8080 "$work/learnbox" >"$work/learnbox.log" 2>&1 &
pid=$!
trap 'kill $pid 2>/dev/null || true' EXIT

echo "==> smoke"
if ! "$root/scripts/smoke.sh" http://127.0.0.1:8080; then
  echo "--- learnbox log (last 20 lines)"
  tail -20 "$work/learnbox.log"
  exit 1
fi
