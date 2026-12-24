#!/usr/bin/env bash
# Fails if learnbox.env.example and the env file install.sh writes list
# different keys, or if the example carries a value for LEARNBOX_ACCESS_AUD.
set -euo pipefail
cd "$(dirname "$0")/.."
keys() { grep -oE '^LEARNBOX_[A-Z_]+=' | sort -u; }
ex=$(keys < learnbox.env.example)
# the heredocs that write /etc/learnbox.env (not the commented examples)
inst=$(sed -n '/cat > \/etc\/learnbox.env/,/^EOF$/p;/cat >> \/etc\/learnbox.env <<ENVEOF/,/^ENVEOF$/p' scripts/install.sh | keys)
if ! diff <(echo "$ex") <(echo "$inst"); then
  echo "learnbox.env.example and install.sh list different keys" >&2; exit 1
fi
if grep -qE '^LEARNBOX_ACCESS_AUD=.+' learnbox.env.example; then
  echo "learnbox.env.example must not carry an ACCESS_AUD value" >&2; exit 1
fi
git check-ignore -q .env || { echo ".env is not git-ignored" >&2; exit 1; }
echo "ok: example matches install.sh, .env ignored"
