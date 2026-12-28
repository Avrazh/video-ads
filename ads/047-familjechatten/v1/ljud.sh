#!/usr/bin/env bash
# Sänker notisljuden till högst −12 dB topp. Musik läggs på i appen, så −15 LUFS gäller inte här.
set -euo pipefail
cd "$(dirname "$0")"; V=reset-047-v1.mp4
P=$(ffmpeg -hide_banner -i $V -vn -af volumedetect -f null - 2>&1 | awk '/max_volume/ {print $(NF-1)}')
ffmpeg -v error -y -i $V -c:v copy -af "volume=$(awk -v p="$P" 'BEGIN{print -12-p}')dB" -c:a aac -b:a 192k tmp.mp4 && mv tmp.mp4 $V
