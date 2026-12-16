#!/usr/bin/env bash
# Renderar en Hyperframes-annons: tools/hyperframes/render.sh ads/NNN-namn/vX
# Kräver index.html + assets.txt (sökvägar från repo-roten) i versionsmappen. Ingen telemetri till HeyGen.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"; V="$REPO/$1"; NAME="$(basename "$(dirname "$V")")"; VER="$(basename "$V")"
WORK="${HF_WORK:-${TMPDIR:-/tmp}/hf-work}"; mkdir -p "$WORK"
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1
[ -d "$WORK/repo" ] || git clone -q --depth 1 https://github.com/heygen-com/hyperframes.git "$WORK/repo"
CLI="node $WORK/repo/skills/hyperframes/scripts/plugin-cli.mjs"
P="$WORK/proj-$NAME-$VER"; [ -d "$P" ] || (cd "$WORK" && $CLI init "proj-$NAME-$VER" --skip-skills >/dev/null)
mkdir -p "$P/assets"
[ -f "$WORK/gsap.min.js" ] || (cd "$WORK" && npm pack gsap@3.15.0 --silent >/dev/null && tar xzf gsap-3.15.0.tgz && cp package/dist/gsap.min.js "$WORK/")
cp "$WORK/gsap.min.js" "$P/assets/"
while read -r f; do [ -n "$f" ] && cp "$REPO/$f" "$P/assets/"; done < "$V/assets.txt"
cp "$V/index.html" "$P/index.html"
cd "$P"; $CLI check --json > "$WORK/check-$NAME-$VER.json" || true
$CLI render -o "$V/reset-${NAME%%-*}-$VER.mp4"
