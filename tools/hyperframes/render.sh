#!/usr/bin/env bash
# Renderar en Hyperframes-annons: tools/hyperframes/render.sh ads/NNN-namn/vX
# Kräver index.html + assets.txt (sökvägar från repo-roten) i versionsmappen. Ingen telemetri till HeyGen.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"; V="$REPO/$1"; NAME="$(basename "$(dirname "$V")")"; VER="$(basename "$V")"
WORK="${HF_WORK:-${TMPDIR:-/tmp}/hf-work}"; mkdir -p "$WORK"
export DO_NOT_TRACK=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1
# Låst version, så att en ombyggd video blir så lik originalet som möjligt (färdiga videor sparas inte i git).
HF_REV=fad85485fb3ab694480467263624e113993cffde
[ -d "$WORK/repo/.git" ] || { git init -q "$WORK/repo"; git -C "$WORK/repo" remote add origin https://github.com/heygen-com/hyperframes.git; }
if [ "$(git -C "$WORK/repo" rev-parse -q --verify HEAD || true)" != "$HF_REV" ]; then
  git -C "$WORK/repo" fetch -q --depth 1 origin "$HF_REV"; git -C "$WORK/repo" checkout -q "$HF_REV"
fi
CLI="node $WORK/repo/skills/hyperframes/scripts/plugin-cli.mjs"
P="$WORK/proj-$NAME-$VER"; [ -d "$P" ] || (cd "$WORK" && $CLI init "proj-$NAME-$VER" --skip-skills >/dev/null)
mkdir -p "$P/assets"
[ -f "$WORK/gsap.min.js" ] || (cd "$WORK" && npm pack gsap@3.15.0 --silent >/dev/null && tar xzf gsap-3.15.0.tgz && cp package/dist/gsap.min.js "$WORK/")
cp "$WORK/gsap.min.js" "$P/assets/"
while read -r f; do [ -n "$f" ] && cp "$REPO/$f" "$P/assets/"; done < "$V/assets.txt"
cp "$V/index.html" "$P/index.html"
cd "$P"; $CLI check --json > "$WORK/check-$NAME-$VER.json" || true
OUT="$V/reset-${NAME%%-*}-$VER.mp4"
$CLI render -o "$OUT"
# Ljudet ska ligga på ca −15 LUFS (−14 till −16). Hamnar det utanför normaliseras det; bilden kopieras orörd.
I=$(ffmpeg -hide_banner -nostats -i "$OUT" -vn -af ebur128 -f null - 2>&1 | awk '/^ +I:/ {v=$2} END {print v}')
if [ -n "$I" ] && awk -v i="$I" 'BEGIN {exit !(i < -16 || i > -14)}'; then
  ffmpeg -v error -y -i "$OUT" -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k "$WORK/loud-$NAME-$VER.mp4"
  mv "$WORK/loud-$NAME-$VER.mp4" "$OUT"; echo "Ljud normaliserat från $I till ca -15 LUFS"
fi
