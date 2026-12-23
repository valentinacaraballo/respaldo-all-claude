set -e
cd /tmp/claude-0/s/822138344837/scratchpad/inau2
h=$1; B=$2; N=$3; D=53.0
node rendO.js $PWD/mapa_$h.html $PWD/$B $D 0.4 $PWD/mid_$h.mp4
[ -f p1.mp4 ] || true
ffmpeg -v error -y -i ../corr/voz_belgrano.wav -af "adelay=400|400,apad,atrim=0:$D,pan=stereo|c0=c0|c1=c0" -ar 48000 -c:a aac -b:a 192k voz_$h.m4a
ffmpeg -v error -y -i mid_$h.mp4 -i voz_$h.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest mid_${h}_a.mp4
P1=$(ffprobe -v error -show_entries format=duration -of csv=p=0 p1.mp4)
O1=$(python3 -c "print($P1-0.4)"); O2=$(python3 -c "print($P1-0.4+$D-0.4)")
ffmpeg -v error -y -i p1.mp4 -i mid_${h}_a.mp4 -i p3.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=$O1[a];[a][2:v]xfade=transition=fade:duration=0.4:offset=$O2,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.4[x];[x][2:a]acrossfade=d=0.4[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k "Inauguracion Metrotranvia Benegas - $N.mp4"
echo DONE $h
