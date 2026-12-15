#!/usr/bin/env bash
# Builds learnbox, starts it the way the box runs it (a learner user, Python,
# the built web pages) and runs scripts/smoke.sh against it. For CI (the
# smoke job in .github/workflows/ci.yml) and for a local check, after the web
# pages are built:
#
#   docker run --rm -v "$PWD:/w" -w /w/web node:lts sh -c 'npm ci && npm run build'
#   docker run --rm -v "$PWD:/w" -w /w golang:latest bash scripts/ci-smoke.sh
#
# Needs root (it adds the learner user); run it only in a throwaway container.
set -euo pipefail

[[ $(id -u) -eq 0 ]] || { echo "ci-smoke.sh: run as root in a throwaway container" >&2; exit 2; }
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)

[[ -f "$root/web/dist/index.html" ]] || { echo "ci-smoke.sh: build the web pages first (web/dist)" >&2; exit 2; }

echo "==> learner user, python"
command -v python3 >/dev/null || { echo "ci-smoke.sh: no python3 in this image" >&2; exit 2; }
command -v python >/dev/null || ln -s "$(command -v python3)" /usr/local/bin/python
id learner >/dev/null 2>&1 || useradd -m learner

echo "==> build"
(cd "$root" && go build -o "$work/learnbox" ./cmd/learnbox)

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
