set -e
cd /tmp/claude-0/s/822138344837/scratchpad/stm/w
ffmpeg -v error -y -i /tmp/claude-0/s/822138344837/scratchpad/stm/w/../salida.mp4 -vf fps=30,scale=1080:1920,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -an c30.mp4
for V in con_subs sin_subs; do
  rm -rf r_$V; mkdir -p r_$V; cd r_$V; cp ../video_$V.html .; ln -sfn ../assets assets; ln -sfn ../fotos fotos; cp /tmp/claude-0/s/822138344837/scratchpad/stm/w/../../metro/render.js .
  node render.js $PWD/video_$V.html >/dev/null; ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy m.mp4; cd ..
  printf "file 'r_$V/m.mp4'\nfile 'c30.mp4'\n" > l_$V.txt; ffmpeg -v error -y -f concat -safe 0 -i l_$V.txt -c copy v_$V.mp4
done
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v_con_subs.mp4)
ffmpeg -v error -y -i /tmp/claude-0/s/822138344837/scratchpad/stm/w/../in.mov -vn -af "apad,atrim=0:$T,loudnorm=I=-14:TP=-1.5" -ar 48000 a.wav
ffmpeg -v error -y -i v_con_subs.mp4 -i a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "Metrotranvia combinaciones 101 y 103 - con subtitulos.mp4"
ffmpeg -v error -y -i v_sin_subs.mp4 -i a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "Metrotranvia combinaciones 101 y 103 - sin subtitulos.mp4"; echo DONE
