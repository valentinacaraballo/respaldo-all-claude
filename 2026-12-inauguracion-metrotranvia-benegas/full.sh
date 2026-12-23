set -e
cd /tmp/claude-0/s/822138344837/scratchpad/inau
V=../stm/in.mov; D=52.4
node rend2.js $PWD/mapa2.html $D 0.4
# voz sola, alineada (0.4 s de entrada)
ffmpeg -v error -y -i $V -vn -af "loudnorm=I=-14:TP=-1.5,adelay=400|400,apad,atrim=0:$D,aresample=48000,pan=stereo|c0=c0|c1=c0" -c:a aac -b:a 192k voz.m4a
ffmpeg -v error -y -i exp_bg.mp4 -i voz.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest "Explicacion Metrotranvia - con voz.mp4"
ffmpeg -v error -y -i exp_bg.mp4 -an -c:v copy "Explicacion Metrotranvia - sin voz.mp4"
cp exp_alpha.mov "Explicacion Metrotranvia - sin fondo (transparente).mov"
# video completo: gobernador 0-8.03 + explicacion + gobernador desde 45.23
ffmpeg -v error -y -t 8.033 -i in.mp4 -c:v libx264 -preset veryfast -crf 16 -r 30 -c:a aac -ar 48000 -ac 2 p1.mp4
ffmpeg -v error -y -ss 45.233 -i in.mp4 -c:v libx264 -preset veryfast -crf 16 -r 30 -c:a aac -ar 48000 -ac 2 p3.mp4
ffmpeg -v error -y -ss 8.033 -t 37.2 -i in.mp4 -ss 10 -t 18 -i in.mp4 -i voz.m4a -filter_complex "[0:a][1:a]acrossfade=d=1.5[mus];[mus]volume=0.2,atrim=0:$D,aresample=48000[m];[2:a]aresample=48000[v];[v][m]amix=inputs=2:normalize=0:duration=first[a]" -map "[a]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i exp_bg.mp4 -i mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest p2.mp4
P1=$(ffprobe -v error -show_entries format=duration -of csv=p=0 p1.mp4)
O1=$(python3 -c "print($P1-0.4)"); O2=$(python3 -c "print($P1-0.4+$D-0.4)")
ffmpeg -v error -y -i p1.mp4 -i p2.mp4 -i p3.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=$O1[a];[a][2:v]xfade=transition=fade:duration=0.4:offset=$O2,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.4[x];[x][2:a]acrossfade=d=0.4[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k "Inauguracion Metrotranvia Benegas - con explicacion.mp4"
echo DONE
