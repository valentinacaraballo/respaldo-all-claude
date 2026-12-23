# bash arma.sh html prefix "Nombre"
set -e
cd /tmp/claude-0/s/822138344837/scratchpad/inau
H=$1; P=$2; N=$3; D=50.8
node rendS.js $PWD/$H $D 0.4 $P
ffmpeg -v error -y -i ../corr/voz_corr.wav -af "adelay=400|400,apad,atrim=0:$D,pan=stereo|c0=c0|c1=c0" -ar 48000 -c:a aac -b:a 192k ${P}_voz.m4a
ffmpeg -v error -y -i ${P}_bg.mp4 -i ${P}_voz.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest "Explicacion Metrotranvia $N - con voz.mp4"
ffmpeg -v error -y -i ${P}_bg.mp4 -an -c:v copy "Explicacion Metrotranvia $N - sin voz.mp4"
ffmpeg -v error -y -ss 8.033 -t 37.2 -i in.mp4 -ss 10 -t 16 -i in.mp4 -i ${P}_voz.m4a -filter_complex "[0:a][1:a]acrossfade=d=1.5[mus];[mus]volume=0.2,atrim=0:$D,aresample=48000[m];[2:a]aresample=48000[v];[v][m]amix=inputs=2:normalize=0:duration=first[a]" -map "[a]" -c:a aac -b:a 192k ${P}_mix.m4a
ffmpeg -v error -y -i ${P}_bg.mp4 -i ${P}_mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest ${P}_p2.mp4
P1=$(ffprobe -v error -show_entries format=duration -of csv=p=0 p1.mp4)
O1=$(python3 -c "print($P1-0.4)"); O2=$(python3 -c "print($P1-0.4+$D-0.4)")
ffmpeg -v error -y -i p1.mp4 -i ${P}_p2.mp4 -i p3.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=$O1[a];[a][2:v]xfade=transition=fade:duration=0.4:offset=$O2,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.4[x];[x][2:a]acrossfade=d=0.4[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k "Inauguracion Metrotranvia Benegas $N - completo.mp4"
echo DONE $P
