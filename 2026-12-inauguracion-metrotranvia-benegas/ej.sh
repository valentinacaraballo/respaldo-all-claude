set -e
cd /tmp/claude-0/s/822138344837/scratchpad/inau
V=../stm/in.mov
ffmpeg -v error -y -ss 8.0 -t 34.8 -i in.mp4 -an -c:v libx264 -preset veryfast -crf 16 bgm.mp4
node rend.js $PWD/mapa.html $PWD/bgm.mp4 34.8 0.4 $PWD/mid_v.mp4
ffmpeg -v error -y -ss 4.0 -t 3.8 -i in.mp4 -c:v libx264 -preset veryfast -crf 18 -r 30 -c:a aac -ar 48000 -ac 2 intro.mp4
ffmpeg -v error -y -i $V -ss 8.0 -t 34.8 -i in.mp4 -filter_complex "[0:a]atrim=0:34.4,loudnorm=I=-14:TP=-1.5,adelay=400|400,aresample=48000,pan=stereo|c0=c0|c1=c0[v];[1:a]volume=0.22,aresample=48000[m];[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:34.8[a]" -map "[a]" -c:a aac -ar 48000 mid_a.m4a
ffmpeg -v error -y -i mid_v.mp4 -i mid_a.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest mid.mp4
ffmpeg -v error -y -i intro.mp4 -i mid.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=3.3,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.5[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k "Ejemplo - Inauguracion Metrotranvia con explicacion.mp4"
echo DONE
