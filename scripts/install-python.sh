#!/usr/bin/env bash
# Puts the newest stable Python (3.15 or later) under the learner's ~/.venv.
# Run by install.sh, as root:
#
#   scripts/install-python.sh <learner user> <toolchain dir>
#
# Debian 13 ships 3.13, and the lessons follow the current Python (the
# Official Tutorial section is 3.15's). python.org publishes no Linux builds,
# so this takes the one uv and others use, python-build-standalone, checked
# against the SHA-256 list published with it. Nothing is pinned: each update
# picks up the newest stable release, but waits for x.y.1: packages often have
# no build for an x.y.0 yet, and the AWS tools (install.sh) need theirs. The
# system's python3 is left alone; the voice service has its environment on it.
#
# Safe to re-run. If GitHub cannot be reached and a good enough Python is
# already here, that one stays. When the version changes, ~/.venv is rebuilt
# and the packages the learner had installed are installed again.
set -euo pipefail

LEARNER=${1:?learner user}
TOOLS=${2:?toolchain dir}
MIN=3.15
URL=https://github.com/astral-sh/python-build-standalone/releases/latest/download
LHOME=$(getent passwd "$LEARNER" | cut -d: -f6)
VENV="$LHOME/.venv"
BASE="$TOOLS/python"

die() { printf '\n\033[31mERROR:\033[0m %s\n' "$*" >&2; exit 1; }
as_learner() {
  runuser -u "$LEARNER" -- env HOME="$LHOME" USER="$LEARNER" LOGNAME="$LEARNER" PATH="$PATH" "$@"
}
version_of() { "$1" -c 'import platform; print(platform.python_version())' 2>/dev/null || true; }
new_enough() { [ -n "$1" ] && [ "$(printf '%s\n%s\n' "$MIN" "$1" | sort -V | head -1)" = "$MIN" ]; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# ------------------------------------------------------------- the newest one
have=$(version_of "$BASE/bin/python3")
if curl -fsSL --retry 2 "$URL/SHA256SUMS" -o "$TMP/sums"; then
  # A pre-release (3.16.0a3) or a first release (3.16.0) does not match.
  line=$(grep -E '  cpython-3\.[0-9]+\.[1-9][0-9]*\+[0-9]+-x86_64-unknown-linux-gnu-install_only_stripped\.tar\.gz$' "$TMP/sums" |
    sort -V -k2 | tail -1) || true
  file=${line##* }
  want=${file#cpython-}
  want=${want%%+*}
  new_enough "$want" || die "no stable Python $MIN or later in the release list"
  if [ "$have" != "$want" ]; then
    curl -fsSL --retry 2 "$URL/${file/+/%2B}" -o "$TMP/python.tgz"
    echo "${line%% *}  $TMP/python.tgz" | sha256sum -c --quiet - || die "checksum mismatch for $file"
    install -d "$TOOLS"
    rm -rf "$BASE.new"
    mkdir "$BASE.new"
    tar -C "$BASE.new" --strip-components=1 --no-same-owner -xzf "$TMP/python.tgz"
    [ "$(version_of "$BASE.new/bin/python3")" = "$want" ] || die "the downloaded Python does not start"
    rm -rf "$BASE"
    mv "$BASE.new" "$BASE"
    chmod -R a+rX "$BASE"
    have=$want
  fi
elif new_enough "$have"; then
  echo "  could not reach GitHub; staying on Python $have"
else
  die "could not download Python $MIN or later"
fi

# ------------------------------------------------------- the learner's ~/.venv
if [ "$(version_of "$VENV/bin/python")" != "$have" ] ||
  [ "$(readlink -f "$VENV/bin/python")" != "$(readlink -f "$BASE/bin/python3")" ]; then
  : > "$TMP/packages"
  if [ -d "$VENV" ]; then
    # Names only: old pins may not have a build for the new Python. The list
    # is read from the folders, because the old Python may already be gone.
    find "$VENV"/lib/python3*/site-packages -maxdepth 1 -name '*.dist-info' -printf '%f\n' |
      sed 's/-[^-]*\.dist-info$//' | sort -u | grep -vx 'pip' > "$TMP/packages" || true
    rm -rf "$VENV.old"
    mv "$VENV" "$VENV.old"
  fi
  if ! as_learner "$BASE/bin/python3" -m venv "$VENV"; then
    rm -rf "$VENV"
    [ -d "$VENV.old" ] && mv "$VENV.old" "$VENV"
    die "could not create $VENV"
  fi
  missing=0
  while read -r pkg; do
    as_learner "$VENV/bin/pip" install -q --disable-pip-version-check "$pkg" </dev/null ||
      { missing=1; echo "  WARNING: $pkg did not install on Python $have"; }
  done < "$TMP/packages"
  # Anything that did not come across is still in the old environment.
  if [ "$missing" -eq 0 ]; then
    rm -rf "$VENV.old"
  elif [ -d "$VENV.old" ]; then
    echo "  the previous environment is kept in $VENV.old"
  fi
fi
as_learner "$VENV/bin/pip" install -q --upgrade pip pytest
echo "  Python $(version_of "$VENV/bin/python") in $VENV"
