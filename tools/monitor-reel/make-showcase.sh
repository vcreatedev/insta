#!/usr/bin/env bash
# Website showcase reel from a shot list (sections chosen per site; desktop + phone; minimal text).
# usage: tools/monitor-reel/make-showcase.sh SHOTS.json SONG.mp3 OUT.mp4
# SHOTS.json holds url, client, site, song_start (seconds into the song), length, and desktop/mobile actions.
# env: CACHE=<dir> keeps recordings (RERECORD=1 forces)  CRF=19
set -e
D=$(cd "$(dirname "$0")" && pwd); SHOTS=$1; SONG=$2; OUT=$3
CACHE=${CACHE:-$(mktemp -d)}; T=$(mktemp -d); export NODE_PATH=$(npm root -g)
if [ -n "$RERECORD" ] || [ ! -f "$CACHE/d/s0000.jpg" ] || [ ! -f "$CACHE/m/s0000.jpg" ]; then
  rm -rf "$CACHE/d" "$CACHE/m"
  node "$D/record-shots.js" "$SHOTS" desktop "$CACHE/d" & node "$D/record-shots.js" "$SHOTS" mobile "$CACHE/m" & wait
fi
python3 "$D/showcase.py" "$SHOTS" "$CACHE/d" "$CACHE/m" "$T/frames"
read SS LEN < <(python3 -c "import json;s=json.load(open('$SHOTS'));print(s['song_start'],s['length'])")
DUR=$(python3 -c "import glob;print(len(glob.glob('$T/frames/*.jpg'))/30)")
ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -ss "$SS" -i "$SONG" -map 0:v -map 1:a \
  -af "afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print($DUR-1.6)"):d=1.6" \
  -c:v libx264 -pix_fmt yuv420p -crf ${CRF:-19} -preset slow -c:a aac -b:a 192k -t "$DUR" -movflags +faststart "$OUT"
rm -rf "$T"; echo "wrote $OUT ($DUR s)"
