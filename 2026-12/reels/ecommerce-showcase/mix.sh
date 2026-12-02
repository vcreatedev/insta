#!/bin/bash
# usage: ./mix.sh <voice.mp3|-> <framesDir> <out.mp4>   (voice "-" = music+effects only)
# Voice is ducked-over music: the bed drops while V speaks, then loudness is normalised for Instagram.
V=$1; F=$2; O=$3; cd "$(dirname "$0")"
if [ "$V" = "-" ]; then AF="acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"; IN=(-i bed.wav)
else AF="[2:a]volume=0.55[bed];[1:a]apad[vp];[vp]asplit=2[vo][sc];[bed][sc]sidechaincompress=threshold=0.03:ratio=8:attack=5:release=250[ducked];[vo][ducked]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9"; IN=(-i "$V" -i bed.wav); fi
if [ "$V" = "-" ]; then
 ffmpeg -v error -y -framerate 30 -i "$F/%04d.jpg" "${IN[@]}" -af "$AF" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 44100 -movflags +faststart -shortest "$O"
else
 ffmpeg -v error -y -framerate 30 -i "$F/%04d.jpg" "${IN[@]}" -filter_complex "$AF" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 44100 -movflags +faststart -shortest "$O"
fi
