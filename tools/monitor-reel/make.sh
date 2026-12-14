#!/usr/bin/env bash
# Monitor reel: website (preloader + scroll animations) on a curved monitor, straight view.
# BG=<background png>, VIEWPORT=1440x700 (match screen shape), V=tools/monitor-reel/v-pose-pointing-up-clean.png to include V. usage: tools/monitor-reel/make.sh URL OUT.mp4 "Headline" "Blue subline" [seconds]
set -e
export VIEWPORT=${VIEWPORT:-1440x700}
D=$(cd "$(dirname "$0")" && pwd); URL=$1; OUT=$2; L1=$3; L2=$4; SECS=${5:-18}
T=$(mktemp -d)
NODE_PATH=$(npm root -g) node "$D/record-live.js" "$URL" "$T/site" "$SECS" 6
python3 "$D/composite.py" "${BG:-$D/bg-monitor-C-straight-16x9.png}" "$T/site" "${V:-none}" \
  "$D/../../brand/vcreate-logo-white.png" "$D/SpaceGrotesk.ttf" "$T/frames" "$L1" "$L2"
ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow -movflags +faststart "$OUT"
rm -rf "$T"; echo "wrote $OUT"
