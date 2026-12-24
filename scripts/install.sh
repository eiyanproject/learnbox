#!/usr/bin/env bash
# Installs learnbox inside its LXC. Run as root from the repo checkout
# (normally /opt/learnbox, cloned by create-lxc.sh):
#
#   /opt/learnbox/scripts/install.sh
#   /opt/learnbox/scripts/install.sh --no-rust       # skip the Rust toolchain
#   /opt/learnbox/scripts/install.sh --no-java       # skip the JDK and JUnit
#   /opt/learnbox/scripts/install.sh --no-dotnet     # skip the .NET SDK (569MB)
#   /opt/learnbox/scripts/install.sh --no-octave     # skip Octave, the MATLAB engine (620MB)
#   /opt/learnbox/scripts/install.sh --no-aws        # skip the AWS CLI and its emulator (450MB)
#   /opt/learnbox/scripts/install.sh --no-projects   # skip PostgreSQL, Redis and the Real World Projects libraries (400MB)
#   /opt/learnbox/scripts/install.sh --no-exercism   # skip the practice import
#   /opt/learnbox/scripts/install.sh --no-tts        # skip Listen, the voice service (ffmpeg + ~200MB model)
#
# Idempotent: safe to re-run. update.sh re-runs it after every pull, so
# anything added here reaches existing installs on their next update.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

cd "$(dirname "$0")/.."
ROOT="$PWD"

WITH_RUST=1
WITH_JAVA=1
WITH_DOTNET=1
WITH_OCTAVE=1
WITH_AWS=1
WITH_PROJECTS=1
WITH_EXERCISM=1
WITH_TTS=1
for a in "$@"; do
  case "$a" in
    --no-rust) WITH_RUST=0 ;;
    --no-java) WITH_JAVA=0 ;;
    --no-dotnet) WITH_DOTNET=0 ;;
    --no-octave) WITH_OCTAVE=0 ;;
    --no-aws) WITH_AWS=0 ;;
    --no-projects) WITH_PROJECTS=0 ;;
    --no-exercism) WITH_EXERCISM=0 ;;
    --no-tts) WITH_TTS=0 ;;
    -h|--help) sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "unknown option: $a" >&2; exit 2 ;;
  esac
done

LEARNER=learner
DATA_DIR=/var/lib/learnbox
TOOLS=/opt/learnbox-toolchain       # build-only toolchains, outside the checkout
CACHE=/var/cache/learnbox-build

# The AWS lessons run the real AWS CLI against moto, an emulator of the AWS
# APIs. Both are pinned: the lessons are checked against these versions'
# output, and a new moto can change what an emulated call returns.
AWSCLI_VERSION=1.46.3
MOTO_VERSION=5.2.5

# Pinned build toolchains. Bump deliberately; the checksums come from
# https://go.dev/dl/?mode=json and https://nodejs.org/dist/<v>/SHASUMS256.txt
GO_VERSION=1.26.8
GO_SHA256=d0f743b33e8d8945e6b1f432edd15785c70507121d6e2a723b21285eddf8b57b
NODE_VERSION=v24.21.0
NODE_SHA256=6e1db87ef58b8819e5d5402eff1536491b18edd8eb7bee5ef7897876e88dc5ff
# The JUnit console launcher is a single jar, which is why the Java lessons
# need no Maven or Gradle: javac plus this is the whole toolchain.
JUNIT_VERSION=1.11.4
JUNIT_SHA256=b016ef6b1c3454d6d7c2c88ce081dabf289699686af6622d6e4e2e1b54b4a2fc
# The .NET SDK ships as a tarball, like Go and Node, so it is pinned the same
# way rather than pulled from a third-party apt repository.
DOTNET_VERSION=8.0.404
DOTNET_SHA256=5bf340ba6acb314c703c2492a3a6e1530d7cdbfd3b5bf86788ee8b4afefd3573

# pct exec does not promise a useful PATH, and this script calls tools in
# /usr/local/bin (the wrappers it installs) and /sbin (runuser). Set one
# rather than inherit whatever the caller happened to have.
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
export PATH

as_learner() {
  runuser -u "$LEARNER" -- env HOME="/home/$LEARNER" USER="$LEARNER" LOGNAME="$LEARNER"     PATH="$PATH" "$@"
}
say() { printf '\n\033[36m==>\033[0m %s\n' "$*"; }
die() { printf '\n\033[31mERROR:\033[0m %s\n' "$*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || die "run as root"
[ "$(uname -m)" = "x86_64" ] || die "only x86_64 is supported (pinned toolchain downloads)"

# ---------------------------------------------------------------- system
say "Packages"
apt-get update -q
apt-get install -y -q --no-install-recommends \
  ca-certificates curl git less nano vim-tiny procps locales tmux \
  build-essential pkg-config \
  python3 python3-venv python3-dev \
  iproute2 iputils-ping util-linux

say "Security updates (unattended-upgrades)"
# Debian's own security origin only, applied daily. No automatic reboot: a
# kernel update waits for the next host reboot (the CT shares the host kernel).
# Learner-facing toolchains are pinned elsewhere and not touched by this.
apt-get install -y -q --no-install-recommends unattended-upgrades
cat > /etc/apt/apt.conf.d/20auto-upgrades <<'CONF'
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
CONF
systemctl enable --now apt-daily.timer apt-daily-upgrade.timer >/dev/null 2>&1 || true

say "Locale"
sed -i 's/^# *en_US.UTF-8/en_US.UTF-8/' /etc/locale.gen
locale-gen >/dev/null
update-locale LANG=en_US.UTF-8

say "Learner user"
# The learner owns the workspace and every shell the web terminal opens. The
# service runs as root and drops to this user for anything it starts, so a
# stray `rm -rf ~` in the terminal cannot touch the app, lessons, or progress.
id "$LEARNER" >/dev/null 2>&1 || useradd --create-home --shell /bin/bash "$LEARNER"
LHOME="/home/$LEARNER"
install -d -o "$LEARNER" -g "$LEARNER" -m 0755 "$LHOME/learn" "$LHOME/scratch" "$LHOME/.cache"
install -d -o root -g root -m 0750 "$DATA_DIR"
chown -R root:root "$ROOT"

say "Cleaning up earlier versions"
# The first deploy (deploy/provision.sh) added a .bashrc block that cd'd into
# ~/learn, which would pull every lesson terminal out of its workspace, and a
# `learnbox` system user the service no longer uses.
if grep -qF "# learnbox: python venv" "$LHOME/.bashrc"; then
  sed -i '/^# learnbox: python venv$/,/^cd "\$HOME\/learn" 2>\/dev\/null || true$/d' "$LHOME/.bashrc"
  echo "  removed old .bashrc block"
fi
if id learnbox >/dev/null 2>&1 && ! pgrep -u learnbox >/dev/null 2>&1; then
  userdel learnbox && echo "  removed unused learnbox user"
fi
chown root:root "$DATA_DIR"

say "Python environment for $LEARNER"
"$ROOT/scripts/install-python.sh" "$LEARNER" "$TOOLS"

# netlab (the CCNA simulator) is shipped on PYTHONPATH rather than pip-installed:
# the repo is root-owned, so an editable install into a learner-owned venv would
# need write access to both. A wrapper puts the console on PATH.
cat > /usr/local/bin/netlab <<NETLAB
#!/bin/sh
exec env PYTHONPATH="$ROOT/lib" "\$HOME/.venv/bin/python" -m netlab "\$@"
NETLAB
chmod 0755 /usr/local/bin/netlab

MARK="# learnbox: environment"
if ! grep -qF "$MARK" "$LHOME/.bashrc"; then
  cat >> "$LHOME/.bashrc" <<'EOF'

# learnbox: environment
[ -f "$HOME/.venv/bin/activate" ] && . "$HOME/.venv/bin/activate"
[ -f "$HOME/.cargo/env" ] && . "$HOME/.cargo/env"
EOF
fi

# A project's terminal gets the project's own Python environment. A login shell
# sets its PATH afresh, so it is activated here, after the learner's own.
if ! grep -qF "# learnbox: project environment" "$LHOME/.bashrc"; then
  cat >> "$LHOME/.bashrc" <<'EOF'

# learnbox: project environment
[ -n "${LEARNBOX_PROJECT_ENV:-}" ] && [ -f "$LEARNBOX_PROJECT_ENV/bin/activate" ] && . "$LEARNBOX_PROJECT_ENV/bin/activate"
EOF
fi

if [ "$WITH_RUST" -eq 1 ]; then
  say "Rust toolchain for $LEARNER"
  if [ ! -x "$LHOME/.cargo/bin/cargo" ]; then
    curl -fsSL https://sh.rustup.rs -o /tmp/rustup-init.sh
    as_learner sh /tmp/rustup-init.sh -y --no-modify-path --profile minimal \
      --component clippy,rustfmt
    rm -f /tmp/rustup-init.sh
  fi
  as_learner "$LHOME/.cargo/bin/rustc" --version
fi

if [ "$WITH_JAVA" -eq 1 ]; then
  say "Java toolchain"
  apt-get install -y -q --no-install-recommends default-jdk-headless
  java -version 2>&1 | head -1
  install -d "$TOOLS/java"
  JUNIT_JAR="$TOOLS/java/junit-platform-console-standalone.jar"
  if [ ! -f "$JUNIT_JAR" ] || ! echo "$JUNIT_SHA256  $JUNIT_JAR" | sha256sum -c --quiet - 2>/dev/null; then
    curl -fsSL "https://repo1.maven.org/maven2/org/junit/platform/junit-platform-console-standalone/$JUNIT_VERSION/junit-platform-console-standalone-$JUNIT_VERSION.jar"       -o "$JUNIT_JAR.new"
    echo "$JUNIT_SHA256  $JUNIT_JAR.new" | sha256sum -c --quiet - || die "checksum mismatch for the JUnit jar"
    mv "$JUNIT_JAR.new" "$JUNIT_JAR"
  fi
  chmod 0644 "$JUNIT_JAR"
  echo "  junit-platform-console-standalone $JUNIT_VERSION"
fi

say "C and C++ toolchain"
# build-essential is already installed above; gcc and g++ are the whole of it.
gcc --version | head -1
g++ --version | head -1

if [ "$WITH_DOTNET" -eq 1 ]; then
  say ".NET SDK $DOTNET_VERSION"
  # libicu is a hard runtime requirement; without it dotnet exits immediately
  # with a globalization error that says nothing useful.
  apt-get install -y -q --no-install-recommends libicu-dev
  install -d "$TOOLS/dotnet"
  if [ "$("$TOOLS/dotnet/dotnet" --version 2>/dev/null)" != "$DOTNET_VERSION" ]; then
    curl -fsSL "https://builds.dotnet.microsoft.com/dotnet/Sdk/$DOTNET_VERSION/dotnet-sdk-$DOTNET_VERSION-linux-x64.tar.gz"       -o /tmp/dotnet.tgz
    echo "$DOTNET_SHA256  /tmp/dotnet.tgz" | sha256sum -c --quiet - || die "checksum mismatch for the .NET SDK"
    rm -rf "$TOOLS/dotnet"
    mkdir -p "$TOOLS/dotnet"
    tar -C "$TOOLS/dotnet" -xzf /tmp/dotnet.tgz
    rm /tmp/dotnet.tgz
  fi
  # A wrapper puts dotnet on the learner's PATH with DOTNET_ROOT set, and
  # points its home and package cache at the learner's own cache directory.
  cat > /usr/local/bin/dotnet <<DOTNETSH
#!/bin/sh
export DOTNET_ROOT="$TOOLS/dotnet"
export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1 DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
export DOTNET_CLI_HOME="\${DOTNET_CLI_HOME:-\$HOME/.cache/dotnet}"
export NUGET_PACKAGES="\${NUGET_PACKAGES:-\$HOME/.cache/nuget}"
exec "$TOOLS/dotnet/dotnet" "\$@"
DOTNETSH
  chmod 0755 /usr/local/bin/dotnet
  install -d -o "$LEARNER" -g "$LEARNER" -m 0755 "$LHOME/.cache/dotnet" "$LHOME/.cache/nuget"
  as_learner /usr/local/bin/dotnet --version
  # First use of the SDK generates its runtime assets and warms the MSBuild
  # caches, which costs about twenty seconds. Pay it here, once, rather than
  # on the learner's first Check.
  WARM=$(mktemp -d)
  cp "$ROOT/lib/csharp/lesson.csproj" "$WARM/"
  cp "$ROOT/lib/csharp/LearnboxTest.cs" "$WARM/"
  chown -R "$LEARNER:$LEARNER" "$WARM"
  as_learner sh -c "cd '$WARM' && /usr/local/bin/dotnet build -c Release --nologo -v q /p:UseSharedCompilation=false" >/dev/null 2>&1     && echo "  build cache warmed" || echo "  warmup build failed (checks will still work, the first one will be slow)"
  rm -rf "$WARM"
fi

if [ "$WITH_OCTAVE" -eq 1 ]; then
  say "Octave (the MATLAB lessons' engine)"
  # MATLAB itself cannot go in here: it is licensed per seat and has no
  # headless install. Octave runs the same core language, and lib/octave
  # supplies the types it lacks - string, table, datetime, categorical.
  #
  # gnuplot-nox, the fonts and ghostscript are what make `print -dpng` work
  # with no display. Without the fonts Octave fails inside the text renderer;
  # without ghostscript it fails on the PNG itself. Neither says so clearly.
  apt-get install -y -q --no-install-recommends     octave gnuplot-nox fonts-freefont-otf ghostscript
  octave-cli --version | head -1
  # Reference BLAS is single-threaded, which is what Debian installs here. If
  # openblas ever arrives, Debian's alternatives switch libblas.so.3 to it and
  # its pool sizes itself from the NODE's core count - nproc reports the host
  # figure inside a cgroup - so it would oversubscribe this container's CPU
  # quota. Pinning costs nothing today and removes that trap.
  as_learner octave --no-gui --quiet --norc     --path "$ROOT/lib/octave" --eval "lbx_show(1);" >/dev/null     && echo "  shim library loads"     || echo "  WARNING: lib/octave did not load"
fi

if [ "$WITH_AWS" -eq 1 ]; then
  say "AWS CLI $AWSCLI_VERSION and the moto $MOTO_VERSION emulator"
  # A venv of its own, root-owned and outside the learner's: the learner's
  # environment stays small, and nothing in it can shadow the tools a
  # lesson's check depends on. awslab (lib/awslab) puts it on sys.path for
  # the checks, and the wrappers below put the commands on PATH.
  # It has to be on the learner's Python: a check loads moto into the
  # learner's pytest, and moto's compiled parts only load in the version they
  # were installed for. So a new Python rebuilds it.
  AWSV="$TOOLS/aws"
  PYV=$("$TOOLS/python/bin/python3" -c 'import sys; print("%d.%d" % sys.version_info[:2])')
  if [ "$("$AWSV/bin/python" -c 'import sys, awscli, moto; print("%d.%d" % sys.version_info[:2], awscli.__version__, moto.__version__)' 2>/dev/null)" != "$PYV $AWSCLI_VERSION $MOTO_VERSION" ]; then
    rm -rf "$AWSV"
    "$TOOLS/python/bin/python3" -m venv "$AWSV"
    "$AWSV/bin/pip" install -q --upgrade pip
    "$AWSV/bin/pip" install -q "awscli==$AWSCLI_VERSION" "moto[server]==$MOTO_VERSION"
  fi
  chmod -R a+rX "$AWSV"
  # `aws` in the terminal is the real CLI, pointed at a private emulator on
  # 127.0.0.1 that awslab starts on first use: no account, no credentials,
  # and nothing sent to the real AWS. The wrappers live in the repo.
  for cmd in aws awslab; do
    rm -f "/usr/local/bin/$cmd"
    ln -s "$ROOT/lib/awslab/wrappers/$cmd" "/usr/local/bin/$cmd"
  done
  # Not through the wrapper: that would start the learner's sandbox now.
  "$AWSV/bin/aws" --version
fi

if [ "$WITH_PROJECTS" -eq 1 ]; then
  say "Real World Projects: PostgreSQL, Redis and the apps' libraries"
  "$ROOT/scripts/install-projects.sh" "$LEARNER" "$TOOLS"
fi

# ---------------------------------------------------------------- build tools
fetch() { # url sha256 dest
  curl -fsSL "$1" -o "$3"
  echo "$2  $3" | sha256sum -c --quiet - || die "checksum mismatch for $1"
}

say "Go $GO_VERSION (build only)"
install -d "$TOOLS" "$CACHE"
if [ "$("$TOOLS/go/bin/go" env GOVERSION 2>/dev/null)" != "go$GO_VERSION" ]; then
  fetch "https://go.dev/dl/go$GO_VERSION.linux-amd64.tar.gz" "$GO_SHA256" /tmp/go.tgz
  rm -rf "$TOOLS/go"
  tar -C "$TOOLS" -xzf /tmp/go.tgz
  rm /tmp/go.tgz
fi

say "Node $NODE_VERSION (build only)"
if [ "$("$TOOLS/node/bin/node" --version 2>/dev/null)" != "$NODE_VERSION" ]; then
  fetch "https://nodejs.org/dist/$NODE_VERSION/node-$NODE_VERSION-linux-x64.tar.gz" "$NODE_SHA256" /tmp/node.tgz
  rm -rf "$TOOLS/node"
  mkdir -p "$TOOLS/node"
  tar -C "$TOOLS/node" --strip-components=1 -xzf /tmp/node.tgz
  rm /tmp/node.tgz
fi

# ---------------------------------------------------------------- build
VERSION=$(git -C "$ROOT" describe --tags --always --dirty 2>/dev/null || echo dev)
COMMIT=$(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null || echo unknown)

say "Building server ($VERSION)"
install -d "$ROOT/bin"
(
  export PATH="$TOOLS/go/bin:$PATH" GOTOOLCHAIN=local GOPATH="$CACHE/gopath" GOCACHE="$CACHE/gocache" CGO_ENABLED=0
  go build -trimpath -ldflags "-s -w -X main.version=$VERSION -X main.commit=$COMMIT" \
    -o "$ROOT/bin/learnbox.new" ./cmd/learnbox
)
mv "$ROOT/bin/learnbox.new" "$ROOT/bin/learnbox"

say "Building frontend"
(
  export PATH="$TOOLS/node/bin:$PATH" npm_config_cache="$CACHE/npm"
  cd "$ROOT/web"
  npm ci --no-audit --no-fund --loglevel=error
  npm run build --silent
)

# ---------------------------------------------------------------- practice
if [ "$WITH_EXERCISM" -eq 1 ]; then
  say "Exercism practice exercises"
  install -d "$DATA_DIR/sources"
  for lang in python rust; do
    [ "$lang" = rust ] && [ "$WITH_RUST" -eq 0 ] && continue
    src="$DATA_DIR/sources/$lang"
    if [ -d "$src/.git" ]; then
      git -C "$src" fetch -q --depth 1 origin main && git -C "$src" reset -q --hard origin/main
    else
      git clone -q --depth 1 "https://github.com/exercism/$lang.git" "$src"
    fi
    LEARNBOX_DATA="$DATA_DIR" "$ROOT/bin/learnbox" import-exercism "$lang" "$src" | sed -n 1p
  done
fi

# ---------------------------------------------------------------- listen
# learnbox-tts reads lessons aloud for the Listen player: Kokoro-82M through
# kokoro-onnx, then ffmpeg (band-pass, de-esser, compressor, loudness). It is
# its own program, run by systemd as its own unprivileged user in its own
# cgroup, started on demand through a Unix socket that only root (learnbox)
# can open, and gone again after 10 idle minutes. Nothing here is pinned:
# the packages are the newest on each install, and the model files are the
# newest kokoro-onnx release's, checked against the SHA-256 digests the
# publisher's release lists.
TTS_HOME=/opt/learnbox-tts
TTS_REPO=thewh1teagle/kokoro-onnx
if [ "$WITH_TTS" -eq 1 ]; then
  say "Listen: the learnbox-tts voice service"
  apt-get install -y -qq --no-install-recommends ffmpeg >/dev/null
  id learnbox-tts >/dev/null 2>&1 ||
    useradd --system --user-group --no-create-home --home-dir /nonexistent --shell /usr/sbin/nologin learnbox-tts
  install -d -m 0755 "$TTS_HOME" "$TTS_HOME/models"
  [ -x "$TTS_HOME/venv/bin/python" ] || python3 -m venv "$TTS_HOME/venv"
  "$TTS_HOME/venv/bin/pip" install -q --upgrade pip
  "$TTS_HOME/venv/bin/pip" install -q --upgrade -r "$ROOT/tts/requirements.txt"

  # The newest release with an English fp16 model and a voices file. fp16:
  # measured fastest per CPU second on this kind of box (int8 is slowest).
  # Each line: name url sha256, as the release's asset digests give them.
  picked=$(curl -fsSL -H "Accept: application/vnd.github+json" "https://api.github.com/repos/$TTS_REPO/releases?per_page=20" |
    python3 -I -c '
import json, re, sys
want = {"model": re.compile(r"^kokoro-v[0-9.]+\.fp16\.onnx$"), "voices": re.compile(r"^voices-v[0-9.]+\.bin$")}
for rel in sorted(json.load(sys.stdin), key=lambda r: r.get("published_at") or "", reverse=True):
    if rel.get("draft") or rel.get("prerelease"):
        continue
    got = {}
    for a in rel.get("assets", []):
        d = a.get("digest") or ""
        for k, rx in want.items():
            if k not in got and rx.match(a["name"]) and d.startswith("sha256:"):
                got[k] = (a["name"], a["browser_download_url"], d[7:])
    if len(got) == 2:
        print(rel["tag_name"])
        for k in ("model", "voices"):
            print(*got[k])
        break
') || die "could not read the kokoro-onnx releases from GitHub"
  [ "$(printf '%s\n' "$picked" | wc -l)" -eq 3 ] || die "no kokoro-onnx release has an English fp16 model and a voices file with published SHA-256 digests"
  tag=$(printf '%s\n' "$picked" | sed -n 1p)
  fetch_model() { # name url sha256 dest
    local dest="$TTS_HOME/models/$4"
    if [ -f "$dest" ] && [ "$(cat "$dest.sha256" 2>/dev/null)" = "$3" ]; then
      echo "  $1: current ($tag)"
      return
    fi
    echo "  $1: downloading ($tag)"
    curl -fsSL -o "$dest.part" "$2" || die "download failed: $2"
    echo "$3  $dest.part" | sha256sum -c --quiet - || { rm -f "$dest.part"; die "$1 does not match the publisher's SHA-256"; }
    mv "$dest.part" "$dest"
    echo "$3" > "$dest.sha256"
  }
  # shellcheck disable=SC2046 # name url sha256: three words by design
  fetch_model $(printf '%s\n' "$picked" | sed -n 2p) kokoro.onnx
  # shellcheck disable=SC2046
  fetch_model $(printf '%s\n' "$picked" | sed -n 3p) voices.bin
  chmod 0644 "$TTS_HOME"/models/*

  # Everything that decides how a chunk sounds. learnbox keys its audio cache
  # on this, so a new model, voice file, package or filter chain re-renders
  # rather than mixing old audio with new.
  {
    cat "$TTS_HOME/models/kokoro.onnx.sha256" "$TTS_HOME/models/voices.bin.sha256"
    sha256sum "$ROOT/tts/learnbox_tts.py" | cut -d' ' -f1
    "$TTS_HOME/venv/bin/pip" show kokoro-onnx onnxruntime | grep -E '^(Name|Version):'
    ffmpeg -hide_banner -version | head -1
  } | sha256sum | cut -d' ' -f1 > "$TTS_HOME/render.id.new"
  mv "$TTS_HOME/render.id.new" "$TTS_HOME/render.id"

  cat > /etc/systemd/system/learnbox-tts.socket <<EOF
[Unit]
Description=learnbox-tts voice service socket (Listen)

[Socket]
ListenStream=/run/learnbox-tts/tts.sock
# Only root - the learnbox service - may connect; never the learner.
SocketUser=root
SocketMode=0600
DirectoryMode=0700
RemoveOnStop=yes

[Install]
WantedBy=sockets.target
EOF

  cat > /etc/systemd/system/learnbox-tts.service <<EOF
[Unit]
Description=learnbox-tts voice service (Listen)
Requires=learnbox-tts.socket

[Service]
Type=simple
User=learnbox-tts
Group=learnbox-tts
ExecStart=$TTS_HOME/venv/bin/python $ROOT/tts/learnbox_tts.py
Environment=LEARNBOX_TTS_HOME=$TTS_HOME
Environment=LEARNBOX_TTS_VERSION=$VERSION
Environment=LEARNBOX_TTS_COMMIT=$COMMIT
Environment=LEARNBOX_TTS_IDLE=600
Environment=LEARNBOX_TTS_THREADS=1
# After a render that leaves it above this, it exits once quiet and the socket
# starts a fresh one: onnxruntime keeps what the longest input needed.
Environment=LEARNBOX_TTS_RSS_MAX_MB=900
Environment=PYTHONUNBUFFERED=1
# Measured on a dev box under this unit: ~545 MB with the model loaded, then
# ~840 MB held and 908 MB at peak over the longest 200-character chunks
# (300-character ones went past 1000 MB and were killed). No swap, so
# going over the cap ends the render (learnbox reports it and the player
# offers a retry) instead of slowing the whole box.
MemoryAccounting=yes
MemoryMax=1000M
MemorySwapMax=0
# One of the CT's two cores at most, and behind learner checks for the rest.
CPUAccounting=yes
CPUQuota=100%
CPUWeight=20
Nice=10
IOWeight=20
TasksMax=64
# It reads its model and writes nothing: no network, no home, no devices.
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
PrivateNetwork=yes
RestrictAddressFamilies=AF_UNIX
CapabilityBoundingSet=
LockPersonality=yes
Restart=on-failure
RestartSec=5
EOF
fi

# ---------------------------------------------------------------- service
say "Service"
if [ ! -f /etc/learnbox.env ]; then
  cat > /etc/learnbox.env <<'EOF'
# learnbox settings. Restart after changes: systemctl restart learnbox
LEARNBOX_ADDR=:8080

# Hostnames you open learnbox by, besides IP addresses and localhost.
# Requests for any other name are refused (DNS-rebinding protection).
# Example: LEARNBOX_ALLOWED_HOSTS=learnbox,learnbox.lan,learnbox.tail1234.ts.net
LEARNBOX_ALLOWED_HOSTS=

# Public hostnames served through Cloudflare Access. Requests for these must
# carry a valid Access token, so a shell is never exposed if the edge policy is
# removed. Set all three or none; see docs/REMOTE-ACCESS.md.
# LEARNBOX_ACCESS_HOSTS=learnbox.eiyanproject.com
# LEARNBOX_ACCESS_TEAM_DOMAIN=<team>.cloudflareaccess.com
# LEARNBOX_ACCESS_AUD=<application audience tag>
LEARNBOX_ACCESS_HOSTS=
LEARNBOX_ACCESS_TEAM_DOMAIN=
LEARNBOX_ACCESS_AUD=

# Limits for everything the learner runs (terminals and checks, combined).
# CPU_MAX is a percentage of one core: 150% is 1.5 of the CT's 2 vCPUs, which
# leaves the service responsive while a check compiles.
LEARNBOX_MEMORY_MAX=1200M
LEARNBOX_SWAP_MAX=512M
LEARNBOX_PIDS_MAX=512
LEARNBOX_CPU_MAX=150%
LEARNBOX_CHECK_TIMEOUT=120s

# Terminal sessions. Detached sessions are killed after IDLE_TIMEOUT; the
# oldest detached one is evicted when MAX_SESSIONS is reached.
LEARNBOX_MAX_SESSIONS=8
LEARNBOX_IDLE_TIMEOUT=4h

# Refuse new shells and checks below this much free space, so a full workspace
# fails with a message instead of breaking every write at once.
LEARNBOX_MIN_FREE_MB=512
EOF
fi

# Listen: added to every install that lacks it. With --no-tts the socket is
# left empty, which turns Listen off (the player says so).
if ! grep -q "^LEARNBOX_TTS_SOCKET=" /etc/learnbox.env; then
  if [ "$WITH_TTS" -eq 1 ]; then tts_socket=/run/learnbox-tts/tts.sock; else tts_socket=; fi
  cat >> /etc/learnbox.env <<ENVEOF

# Listen: lessons read aloud by the learnbox-tts service. An empty socket
# turns it off. VOICE is a Kokoro voice or a blend (name:weight,...); LANG is
# en-gb or en-us. Audio is cached in /var/lib/learnbox/audio, the least
# recently played removed past CACHE_MB.
LEARNBOX_TTS_SOCKET=$tts_socket
LEARNBOX_TTS_VOICE=af_heart:50,bf_emma:50
LEARNBOX_TTS_LANG=en-gb
LEARNBOX_TTS_CACHE_MB=500
ENVEOF
  echo "  added Listen settings to /etc/learnbox.env"
fi

# Existing installs keep their settings; add newly introduced keys they lack.
if ! grep -q "^LEARNBOX_ACCESS_HOSTS=" /etc/learnbox.env; then
  cat >> /etc/learnbox.env <<'ENVEOF'

# Public hostnames served through Cloudflare Access. Requests for these must
# carry a valid Access token, so a shell is never exposed if the edge policy is
# removed. Set all three or none; see docs/REMOTE-ACCESS.md.
LEARNBOX_ACCESS_HOSTS=
LEARNBOX_ACCESS_TEAM_DOMAIN=
LEARNBOX_ACCESS_AUD=
ENVEOF
  echo "  added Cloudflare Access settings to /etc/learnbox.env"
fi

# Same for the resource caps: an install that predates them would otherwise
# keep running with no CPU limit and no disk floor.
if ! grep -q "^LEARNBOX_CPU_MAX=" /etc/learnbox.env; then
  cat >> /etc/learnbox.env <<'ENVEOF'

# CPU cap for everything the learner runs, as a percentage of one core.
LEARNBOX_CPU_MAX=150%
# Terminal sessions: oldest detached one is evicted at MAX_SESSIONS.
LEARNBOX_MAX_SESSIONS=8
LEARNBOX_IDLE_TIMEOUT=4h
# Refuse new shells and checks below this much free space.
LEARNBOX_MIN_FREE_MB=512
ENVEOF
  echo "  added CPU, session and disk limits to /etc/learnbox.env"
fi

# The env file holds the Access audience tag; keep it off other accounts.
chown root:root /etc/learnbox.env
chmod 600 /etc/learnbox.env

# Values handed in through the environment (update-lxc.sh --access-*) are
# written into the env file, so a deploy can configure Access without anyone
# hand-editing a file on the container. Unset variables change nothing.
if [ -n "${LEARNBOX_ACCESS_HOSTS:-}${LEARNBOX_ACCESS_TEAM_DOMAIN:-}${LEARNBOX_ACCESS_AUD:-}" ]; then
  [ -n "${LEARNBOX_ACCESS_HOSTS:-}" ] && [ -n "${LEARNBOX_ACCESS_TEAM_DOMAIN:-}" ] &&
    [ -n "${LEARNBOX_ACCESS_AUD:-}" ] ||
    die "set all three of LEARNBOX_ACCESS_HOSTS, LEARNBOX_ACCESS_TEAM_DOMAIN and LEARNBOX_ACCESS_AUD, or none: two of three fails closed and the hostname stops working"

  # Accept a pasted "https://team.cloudflareaccess.com/" as well as the bare name.
  team=${LEARNBOX_ACCESS_TEAM_DOMAIN#https://}
  team=${team%/}
  case "$team" in
    *.cloudflareaccess.com) ;;
    *) die "LEARNBOX_ACCESS_TEAM_DOMAIN should be the full team domain, e.g. yourteam.cloudflareaccess.com (got '$team')" ;;
  esac
  case "$LEARNBOX_ACCESS_AUD" in
    *[!0-9a-f]* | "") echo "  warning: audience tag is not the usual 64 hex characters - check you copied the AUD tag, not the app id" ;;
  esac

  set_env_key() {
    awk -v k="$1" -v v="$2" '
      $0 ~ "^" k "=" && !done { print k "=" v; done = 1; next }
      { print }
      END { if (!done) print k "=" v }
    ' /etc/learnbox.env > /etc/learnbox.env.new
    cat /etc/learnbox.env.new > /etc/learnbox.env   # keep the original mode
    rm -f /etc/learnbox.env.new
  }
  set_env_key LEARNBOX_ACCESS_HOSTS "$LEARNBOX_ACCESS_HOSTS"
  set_env_key LEARNBOX_ACCESS_TEAM_DOMAIN "$team"
  set_env_key LEARNBOX_ACCESS_AUD "$LEARNBOX_ACCESS_AUD"
  echo "  Cloudflare Access enforced for: $LEARNBOX_ACCESS_HOSTS (team $team)"
fi

# Left empty by --no-octave, so the MATLAB lessons report that Octave was
# skipped rather than failing later with "octave: not found".
OCTAVE_ENV_LINE=""
if [ "$WITH_OCTAVE" -eq 1 ]; then
  OCTAVE_ENV_LINE="Environment=LEARNBOX_OCTAVE_LIB=$ROOT/lib/octave
"
fi

cat > /etc/systemd/system/learnbox.service <<EOF
[Unit]
Description=learnbox learning platform
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
ExecStart=$ROOT/bin/learnbox serve
EnvironmentFile=-/etc/learnbox.env
Environment=LEARNBOX_CONTENT=$ROOT/content
Environment=LEARNBOX_WEB=$ROOT/web/dist
Environment=LEARNBOX_DATA=$DATA_DIR
Environment=LEARNBOX_PYLIB=$ROOT/lib
Environment=LEARNBOX_PROJECTS=$TOOLS/projects
Environment=LEARNBOX_JUNIT_JAR=$TOOLS/java/junit-platform-console-standalone.jar
Environment=LEARNBOX_CTEST_DIR=$ROOT/lib/ctest
Environment=LEARNBOX_CSHARP_LIB=$ROOT/lib/csharp
${OCTAVE_ENV_LINE}WorkingDirectory=$DATA_DIR
# The service manages its own cgroup subtree: an app leaf for itself and a
# learner leaf with memory/pid/cpu limits for shells and checks.
Delegate=yes
KillMode=control-group
Restart=on-failure
RestartSec=2
# A learner process hitting its own memory.max is a normal event - the default
# OOMPolicy would stop learnbox itself when that happens.
OOMPolicy=continue
# Backstop under the per-learner cgroup caps, in case the learner leaf could
# not be created. Leaves headroom on a 2 vCPU CT so the UI still answers.
CPUAccounting=yes
MemoryAccounting=yes
TasksAccounting=yes
CPUQuota=180%
TasksMax=1024
# Do not hot-loop on a config error: five failures in five minutes is enough.
StartLimitIntervalSec=300
StartLimitBurst=5

[Install]
WantedBy=multi-user.target
EOF

if [ -d /run/systemd/system ]; then
  systemctl daemon-reload
  if [ "$WITH_TTS" -eq 1 ]; then
    systemctl enable -q learnbox-tts.socket
    # A running voice service keeps its old code and model until it idles
    # out; stop it so the next Listen starts the new one.
    systemctl stop learnbox-tts.service 2>/dev/null || true
    systemctl restart learnbox-tts.socket
    # Start it once through the socket, so a sandbox or model problem shows
    # now rather than on the first Listen. It exits again after 10 idle minutes.
    if curl -fsS -m 30 --unix-socket /run/learnbox-tts/tts.sock http://learnbox-tts/healthz >/dev/null; then
      ready=""
      for _ in $(seq 1 30); do
        ready=$(curl -s -m 5 --unix-socket /run/learnbox-tts/tts.sock http://learnbox-tts/readyz || true)
        case "$ready" in *'"ready": true'*) break ;; *'"error": "'*) break ;; esac
        sleep 1
      done
      case "$ready" in
        *'"ready": true'*) echo "  learnbox-tts: model loaded" ;;
        *) echo "  WARNING: learnbox-tts did not load its model: ${ready:-no answer}. Listen will not play: journalctl -u learnbox-tts -n 50" ;;
      esac
    else
      echo "  WARNING: learnbox-tts did not start. Listen will not play: journalctl -u learnbox-tts -n 50"
    fi
  fi
  systemctl enable -q learnbox
  systemctl restart learnbox
  port=$(sed -n 's/^LEARNBOX_ADDR=.*:\([0-9]*\)$/\1/p' /etc/learnbox.env | tail -1)
  port=${port:-8080}
  for _ in $(seq 1 20); do
    curl -fsS "http://127.0.0.1:$port/healthz" >/dev/null 2>&1 && break
    sleep 1
  done
  curl -fsS "http://127.0.0.1:$port/healthz" >/dev/null || die "service did not come up: journalctl -u learnbox -n 50"
  curl -fsS "http://127.0.0.1:$port/readyz" || true
  echo
  echo "install OK ($VERSION): http://$(hostname -I | awk '{print $1}'):$port"
else
  echo "systemd is not running here; start manually: $ROOT/bin/learnbox serve"
fi
