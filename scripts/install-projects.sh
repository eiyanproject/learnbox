#!/usr/bin/env bash
# Sets up what the Real World Projects lessons need. Run by install.sh, as
# root:
#
#   scripts/install-projects.sh <learner user> <toolchain dir>
#
#   - PostgreSQL from Debian, reachable only through its local socket, with
#     small buffers and a memory cap of its own (outside the learner's limits)
#   - a PostgreSQL role for the learner, which may create databases
#   - Redis from Debian for background jobs, also only through a local socket
#   - one Python environment per project, <toolchain dir>/projects/<name>, on
#     the same Python as the lessons
#
# The libraries are the newest releases at each run. Each environment is built
# beside the one in use and takes over only after the project's smoke.py
# passes, so a broken release leaves the working one in place.
#
# Safe to re-run. Databases are never touched.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

LEARNER=${1:?learner user}
TOOLS=${2:?toolchain dir}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
ENVS="$TOOLS/projects"
PY="$TOOLS/python/bin/python3"

die() { printf '\n\033[31mERROR:\033[0m %s\n' "$*" >&2; exit 1; }
[ -x "$PY" ] || die "no Python in $TOOLS/python; install-python.sh comes first"

# ----------------------------------------------------------------- PostgreSQL
apt-get install -y -q --no-install-recommends postgresql postgresql-client
PGV=$(find /etc/postgresql -mindepth 1 -maxdepth 1 -printf '%f\n' | sort -V | tail -1)
[ -n "$PGV" ] || die "PostgreSQL is installed but has no cluster in /etc/postgresql"

conf="/etc/postgresql/$PGV/main/conf.d/learnbox.conf"
want=$(cat <<'EOF2'
# Written by learnbox's scripts/install-projects.sh; edits are overwritten.
# One learner on a small machine: no network port, small buffers.
listen_addresses = ''
max_connections = 40
shared_buffers = 32MB
work_mem = 2MB
maintenance_work_mem = 32MB
jit = off
EOF2
)
dropin=/etc/systemd/system/postgresql@.service.d/learnbox.conf
limits=$(printf '# Written by learnbox (scripts/install-projects.sh).\n[Service]\nMemoryMax=300M\nTasksMax=100')
changed=0
if [ "$(cat "$conf" 2>/dev/null)" != "$want" ]; then
  printf '%s\n' "$want" > "$conf"
  chmod 0644 "$conf"
  changed=1
fi
if [ "$(cat "$dropin" 2>/dev/null)" != "$limits" ]; then
  install -d "$(dirname "$dropin")"
  printf '%s\n' "$limits" > "$dropin"
  changed=1
fi
if [ -d /run/systemd/system ]; then
  systemctl daemon-reload
  systemctl enable -q postgresql
  if [ "$changed" -eq 1 ]; then
    systemctl restart "postgresql@$PGV-main"
  else
    systemctl start "postgresql@$PGV-main"
  fi
else
  pg_ctlcluster "$PGV" main restart
fi

as_postgres() { (cd / && runuser -u postgres -- "$@"); }
for _ in $(seq 1 30); do
  as_postgres psql -qAtc 'SELECT 1' >/dev/null 2>&1 && break
  sleep 1
done
as_postgres psql -qAtc 'SELECT 1' >/dev/null || die "PostgreSQL does not answer: journalctl -u postgresql@$PGV-main -n 50"
# Debian lets each system user in as the role of the same name, without a
# password, through the socket only.
if [ "$(as_postgres psql -qAtc "SELECT 1 FROM pg_roles WHERE rolname = '$LEARNER'")" != 1 ]; then
  as_postgres createuser --createdb "$LEARNER"
fi
echo "  PostgreSQL $PGV: $(as_postgres psql -qAtc 'SHOW server_version')"

# ---------------------------------------------------------------------- Redis
# A configuration of our own: Debian's file belongs to the package.
apt-get install -y -q --no-install-recommends redis-server
conf=/etc/redis/learnbox.conf
socket=/run/redis/redis-server.sock
want=$(cat <<EOF2
# Written by learnbox's scripts/install-projects.sh; edits are overwritten.
# Job queues of one learner: no network port, little memory.
port 0
unixsocket $socket
unixsocketperm 777
maxmemory 64mb
maxmemory-policy noeviction
dir /var/lib/redis
save 300 1
logfile ""
EOF2
)
dropin=/etc/systemd/system/redis-server.service.d/learnbox.conf
limits=$(printf '# Written by learnbox (scripts/install-projects.sh).\n[Service]\nExecStart=\nExecStart=/usr/bin/redis-server %s --supervised systemd --daemonize no\nMemoryMax=150M\nTasksMax=50' "$conf")
changed=0
if [ "$(cat "$conf" 2>/dev/null)" != "$want" ]; then
  printf '%s\n' "$want" > "$conf"
  chmod 0644 "$conf"
  changed=1
fi
if [ "$(cat "$dropin" 2>/dev/null)" != "$limits" ]; then
  install -d "$(dirname "$dropin")"
  printf '%s\n' "$limits" > "$dropin"
  changed=1
fi
if [ -d /run/systemd/system ]; then
  systemctl daemon-reload
  systemctl enable -q redis-server
  if [ "$changed" -eq 1 ]; then
    systemctl restart redis-server
  else
    systemctl start redis-server
  fi
elif ! redis-cli -s "$socket" ping >/dev/null 2>&1; then
  install -d -o redis -g redis -m 2755 /run/redis
  runuser -u redis -- redis-server "$conf" --daemonize yes >/dev/null
fi
for _ in $(seq 1 30); do
  [ "$(redis-cli -s "$socket" ping 2>/dev/null)" = PONG ] && break
  sleep 1
done
[ "$(redis-cli -s "$socket" ping 2>/dev/null)" = PONG ] || die "Redis does not answer: journalctl -u redis-server -n 50"
echo "  Redis: $(redis-cli -s "$socket" info server | sed -n 's/^redis_version://p' | tr -d '\r')"

# ------------------------------------------------- one environment per project
install -d "$ENVS"
for dir in "$ROOT"/content/*/_projects/*/; do
  [ -f "$dir/requirements.txt" ] || continue
  name=$(basename "$dir")
  link="$ENVS/$name"
  old=$(readlink -f "$link" || true)
  new="$ENVS/.$name-$(date +%Y%m%d%H%M%S)"
  if ! {
    "$PY" -m venv --prompt "$name" "$new" &&
      "$new/bin/pip" install -q --disable-pip-version-check --upgrade pip &&
      "$new/bin/pip" install -q -r "$dir/requirements.txt" &&
      (cd / && "$new/bin/python" "$dir/smoke.py")
  }; then
    rm -rf "$new"
    [ -d "$old" ] || die "the libraries for $name did not install"
    echo "  WARNING: the newest libraries for $name do not work together; keeping the ones in use"
    continue
  fi
  if [ -d "$old" ] && [ "$("$old/bin/python" -V 2>/dev/null) $("$old/bin/pip" freeze 2>/dev/null)" = "$("$new/bin/python" -V) $("$new/bin/pip" freeze)" ]; then
    rm -rf "$new"
    echo "  $name: libraries are up to date"
    continue
  fi
  chmod -R a+rX "$new"
  ln -sfn "$new" "$link.new"
  mv -T "$link.new" "$link"
  echo "  $name: $("$link/bin/pip" list --format=freeze --disable-pip-version-check | wc -l) packages"
  # An app that is running still has the old files open; it goes next time.
  for past in "$ENVS/.$name-"*; do
    case "$past" in "$new" | "$old") ;; *) rm -rf "$past" ;; esac
  done
done
