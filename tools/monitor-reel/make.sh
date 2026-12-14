#!/usr/bin/env bash
# Monitor reel: website (preloader + scroll animations) on a curved monitor, straight view,
# camera zoom + screen-reactive light. With a song, scrolling and effects are synced to its beats.
# usage: tools/monitor-reel/make.sh URL OUT.mp4 "Client name" "client-url.com" [song.mp3]   (env TAGLINE="...")
# env: BG=<background png>  VIEWPORT=1440x700  V=<V png> to include V  SECS=18 (no song)
#      CACHE=<dir> keeps the recording to re-render without re-recording (RERECORD=1 forces)
set -e
export VIEWPORT=${VIEWPORT:-1440x700}
D=$(cd "$(dirname "$0")" && pwd); URL=$1; OUT=$2; L1=$3; L2=$4; SONG=$5
CACHE=${CACHE:-$(mktemp -d)}; T=$(mktemp -d)
if [ -n "$SONG" ]; then read BAR SEGS < <(python3 "$D/beatsync.py" analyze "$SONG"); export BAR SEGS; fi
if [ -n "$RERECORD" ] || [ ! -f "$CACHE/site/s0000.jpg" ]; then
  rm -rf "$CACHE/site"; NODE_PATH=$(npm root -g) node "$D/record-live.js" "$URL" "$CACHE/site" "${SECS:-18}" 4
fi
if [ -n "$SONG" ]; then python3 "$D/beatsync.py" align "$SONG" "$CACHE"; export BEATS="$CACHE/beats_video.txt"; fi
python3 "$D/composite.py" "${BG:-$D/bg-monitor-C-straight-16x9.png}" "$CACHE/site" "${V:-none}" \
  "$D/../../brand/vcreate-logo-white.png" "$D/SpaceGrotesk.ttf" "$T/frames" "$L1" "$L2"
DUR=$(python3 -c "import glob;print(len(glob.glob('$T/frames/*.jpg'))/30)")
if [ -n "$SONG" ]; then
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -ss "$(cat "$CACHE/a0.txt")" -i "$SONG" -map 0:v -map 1:a \
    -c:v libx264 -pix_fmt yuv420p -crf 15 -preset slow -c:a aac -b:a 192k \
    -af "afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($DUR-1.5)"):d=1.5" -t "$DUR" -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -c:v libx264 -pix_fmt yuv420p -crf 15 -preset slow -movflags +faststart "$OUT"
fi
rm -rf "$T"; echo "wrote $OUT"
