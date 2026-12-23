set -e
cd /tmp/claude-0/s/822138344837/scratchpad/inau
H=$1; P=$2; N=$3; D=53.0
node rendS.js $PWD/$H $D 0.4 $P
ffmpeg -v error -y -i ../corr/voz_belgrano.wav -af "adelay=400|400,apad,atrim=0:$D,pan=stereo|c0=c0|c1=c0" -ar 48000 -c:a aac -b:a 192k ${P}_voz.m4a
ffmpeg -v error -y -i ${P}_bg.mp4 -i ${P}_voz.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest "Explicacion Metrotranvia $N - con voz v2.mp4"
echo DONE $P
