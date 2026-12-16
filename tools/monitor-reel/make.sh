#!/usr/bin/env bash
# Monitor reel: website (preloader + scroll animations) on a curved monitor, straight view,
# camera zoom + screen-reactive light. With a song, scrolling and effects are synced to its beats.
# usage: tools/monitor-reel/make.sh URL OUT.mp4 "Client name" "client-url.com" [song.mp3]   (env TAGLINE="...")
# env: BG=<background png>  VIEWPORT=1440x700  V=<V png> to include V  SECS=18 (no song)
#      NOZOOM=1 static camera (no zooms, no whooshes)   PHONE=0 no phone   BENEFITS="a|b|c" benefit lines   SEGS_MAX=8 (length)   START=<s> trim (default: hero, 1s before first scroll)
#      CURSOR=0 no cursor/hover   SFX=0 no whooshes   SFX_VOL=0.35
#      CACHE=<dir> keeps the recording to re-render without re-recording (RERECORD=1 forces)
set -e
export VIEWPORT=${VIEWPORT:-1440x700}
D=$(cd "$(dirname "$0")" && pwd); URL=$1; OUT=$2; L1=$3; L2=$4; SONG=$5
CACHE=${CACHE:-$(mktemp -d)}; T=$(mktemp -d)
if [ -n "$SONG" ]; then read BAR SEGS < <(python3 "$D/beatsync.py" analyze "$SONG"); SEGS=$(( SEGS > ${SEGS_MAX:-8} ? ${SEGS_MAX:-8} : SEGS )); export BAR SEGS; fi
if [ -n "$RERECORD" ] || [ ! -f "$CACHE/site/s0000.jpg" ]; then
  rm -rf "$CACHE/site"; NODE_PATH=$(npm root -g) node "$D/record-live.js" "$URL" "$CACHE/site" "${SECS:-18}" 4
fi
if [ "${PHONE:-1}" != 0 ]; then   # the same page on a phone, same beat-timed scroll
  if [ -n "$RERECORD" ] || [ ! -f "$CACHE/msite/s0000.jpg" ]; then
    rm -rf "$CACHE/msite"; MOBILE=1 META=meta_m VIEWPORT=390x844 NODE_PATH=$(npm root -g) node "$D/record-live.js" "$URL" "$CACHE/msite" "${SECS:-18}" 4
  fi
  export MOBILE_DIR="$CACHE/msite" SCALE=${SCALE:-1.22} SCREEN_Y=${SCREEN_Y:-560} ZMAX=${ZMAX:-1.5}
fi
# hook: skip the preloader, open on the settled hero 1s before the first scroll
export START=${START:-$(python3 -c "import json;print(max(0,json.load(open('$CACHE/meta.json'))['scrollStart']-1.0))")}
if [ -n "$SONG" ]; then python3 "$D/beatsync.py" align "$SONG" "$CACHE"; export BEATS="$CACHE/beats_video.txt"; fi
export SFX_TIMES="$T/sfx.txt"
python3 "$D/composite.py" "${BG:-$D/bg-monitor-C-straight-16x9.png}" "$CACHE/site" "${V:-none}" \
  "$D/../../brand/vcreate-logo-white.png" "$D/SpaceGrotesk.ttf" "$T/frames" "$L1" "$L2"
DUR=$(python3 -c "import glob;print(len(glob.glob('$T/frames/*.jpg'))/30)")
if [ -n "$SONG" ]; then
  [ -s "$T/sfx.txt" ] && [ "${SFX:-1}" != 0 ] || : > "$T/sfx.txt"
  python3 "$D/sfx.py" "$T/sfx.txt" "$DUR" "$T/sfx.wav"
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -ss "$(python3 -c "print($(cat "$CACHE/a0.txt")+$START)")" -i "$SONG" -i "$T/sfx.wav" -map 0:v \
    -filter_complex "[1:a]afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($DUR-1.5)"):d=1.5[m];[2:a]volume=${SFX_VOL:-0.35}[w];[m][w]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" -map "[a]" \
    -c:v libx264 -pix_fmt yuv420p -crf ${CRF:-19} -preset slow -c:a aac -b:a 192k -t "$DUR" -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -framerate 30 -i "$T/frames/c%04d.jpg" -c:v libx264 -pix_fmt yuv420p -crf ${CRF:-19} -preset slow -movflags +faststart "$OUT"
fi
rm -rf "$T"; echo "wrote $OUT"
