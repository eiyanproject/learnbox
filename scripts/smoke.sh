#!/usr/bin/env bash
# After-update check for learnbox: read-only, no login.
#
#   scripts/smoke.sh http://192.168.0.x:8080
#
# One line per check, "ok <check>" or "FAIL <check>: <why>"; exit 0 only if
# every check passed, 1 if one failed, 2 on bad usage. update-lxc.sh runs it
# last, CI runs it against a fresh build (scripts/ci-smoke.sh), and homelab's
# update playbook runs it after each update. SMOKE_WAIT: seconds to wait for
# health (default 60).
set -uo pipefail

[[ $# -eq 1 ]] || { echo "usage: smoke.sh <base-url>" >&2; exit 2; }
BASE=${1%/}
WAIT=${SMOKE_WAIT:-60}
OK=0 FAILED=0

pass() { echo "ok $1"; OK=$((OK + 1)); }
fail() { echo "FAIL $1: $2"; FAILED=$((FAILED + 1)); }
get() { curl -fsS -m 10 "$1" 2>/dev/null; }

# check NAME URL [MARKER]: 2xx and, when given, MARKER in the body.
check() {
  local body
  if ! body=$(get "$2"); then fail "$1" "$2 did not answer 2xx"; return; fi
  if [[ -n "${3:-}" && "$body" != *"$3"* ]]; then fail "$1" "$2 has no '$3'"; return; fi
  pass "$1"
}

# wait_health URL: retry every 3 s until it answers 2xx or WAIT runs out.
wait_health() {
  local end=$((SECONDS + WAIT)) body
  while :; do
    get "$1" >/dev/null && { pass health; return; }
    if ((SECONDS >= end)); then
      body=$(curl -sS -m 10 "$1" 2>&1 | head -c 300)
      fail health "$1 not ready within ${WAIT}s: ${body:-no answer}"
      return
    fi
    sleep 3
  done
}

wait_health "$BASE/readyz"
if ((FAILED == 0)); then
  metrics=$(get "$BASE/metrics") || metrics=""
  if [[ "$metrics" == *"learnbox_build_info{"* ]]; then
    pass "version $(grep -o 'learnbox_build_info{[^}]*}' <<<"$metrics" | head -1)"
  else
    fail version "$BASE/metrics has no learnbox_build_info"
  fi
  check main-page "$BASE/" "<title>learnbox"
  # With two or more profiles and no cookie, /api/tracks answers 409
  # "choose_profile". Then ask as the first profile: still a read-only GET.
  if curl -sS -m 10 "$BASE/api/tracks" 2>/dev/null | grep -q '"code":"choose_profile"'; then
    pid=$(get "$BASE/api/profiles" | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
    if [[ -z "$pid" ]]; then
      fail tracks "$BASE/api/tracks asks for a profile, and $BASE/api/profiles lists none"
    else
      body=$(curl -fsS -m 10 -b "learnbox_profile=$pid" "$BASE/api/tracks" 2>/dev/null) || body=""
      if [[ "$body" == *'"tracks":[{'* ]]; then
        pass "tracks (as profile $pid)"
      else
        fail tracks "$BASE/api/tracks as profile $pid did not answer 2xx with tracks"
      fi
    fi
  else
    check tracks "$BASE/api/tracks" '"tracks":[{'
  fi
  # Listen: the narration route answers. It never renders (that needs the
  # voice service and takes seconds); whether Listen is on is reported.
  body=$(get "$BASE/api/lessons/python/learn/01-hello-python/narration") || body=""
  case "$body" in
    *'"available":true'*) pass "listen (on)" ;;
    *'"available":false'*) pass "listen (off: $(grep -o '"reason":"[^"]*"' <<<"$body" | cut -d'"' -f4))" ;;
    *) fail listen "$BASE/api/lessons/python/learn/01-hello-python/narration did not answer with a narration" ;;
  esac
fi

echo "smoke: $OK ok, $FAILED failed"
((FAILED == 0))
