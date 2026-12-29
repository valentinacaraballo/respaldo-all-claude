#!/bin/bash
# lote.sh id... : filma y arma cada video
R=/tmp/claude-0/s/822138344837/scratchpad/sk4/video-estilo-pocha/scripts/render.js; B=$(pwd)
for v in "$@"; do cd $B/out/$v; [ -f final.mp4 ] && continue
node $R $PWD/video.html >/dev/null && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy mudo.mp4 && ffmpeg -v error -y -i mudo.mp4 -i audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest t.mp4 && mv t.mp4 final.mp4 && rm -f scene_*.mp4 mudo.mp4 && echo "$(date +%T) $v" >> $B/hechos.txt; done
