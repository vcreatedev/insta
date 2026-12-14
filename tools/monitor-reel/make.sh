#!/usr/bin/env bash
# Monitor reel: website (preloader + scroll animations) on a curved monitor, straight view,
# with camera zoom in/out and screen-reactive room light.
# usage: tools/monitor-reel/make.sh URL OUT.mp4 "Headline" "Blue subline" [scroll-seconds] [audio-file]
# env: BG=<background png>  VIEWPORT=1440x700 (match the screen's shape)  V=<V png> to include V
#      CACHE=<dir> keeps the recording; reuse it to re-render without re-recording (RERECORD=1 forces)
set -e
export VIEWPORT=${VIEWPORT:-1440x700}
D=$(cd "$(dirname "$0")" && pwd); URL=$1; OUT=$2; L1=$3; L2=$4; SECS=${5:-18}; AUDIO=$6
CACHE=${CACHE:-$(mktemp -d)}; T=$(mktemp -d)
if [ -n "$RERECORD" ] || [ ! -f "$CACHE/site/s0000.jpg" ]; then
  rm -rf "$CACHE/site"; NODE_PATH=$(npm root -g) node "$D/record-live.js" "$URL" "$CACHE/site" "$SECS" 6
fi
python3 "$D/composite.py" "${BG:-$D/bg-monitor-C-straight-16x9.png}" "$CACHE/site" "${V:-none}" \
  "$D/../../brand/vcreate-logo-white.png" "$D/SpaceGrotesk.ttf" "$T/frames" "$L1" "$L2"
if [ -n "$AUDIO" ]; then
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -i "$AUDIO" -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow \
    -c:a aac -b:a 192k -af "afade=t=out:st=$(python3 -c "import glob;print(max(0,len(glob.glob('$T/frames/*.jpg'))/30-1.5))"):d=1.5" -shortest -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow -movflags +faststart "$OUT"
fi
rm -rf "$T"; echo "wrote $OUT"
