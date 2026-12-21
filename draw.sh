#!/usr/bin/env bash
set -euo pipefail
g++ -O3 -std=c++17 paint.cc -o output/paint -l:librsvg-2.so.2 -l:libcairo.so.2 -l:libgobject-2.0.so.0
cat portrait.js lens.js drama.js >output/play.cjs
cd output
node play.cjs 0 "$1" | ./paint 1080 | ffmpeg -v error -nostdin -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i pipe:0 -i "$2" -i score.wav -filter_complex "[0:v]ass=captions.ass,format=yuv420p[v];[1:a]highpass=f=65,aresample=48000,asplit=2[voice][key];[2:a]aresample=48000[bg];[bg][key]sidechaincompress=threshold=0.06:ratio=3:attack=12:release=260[bed];[voice][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.6:LRA=9[mix]" -map "[v]" -map "[mix]" -c:v libx264 -threads 4 -preset veryfast -crf 18 -maxrate 9M -bufsize 12M -c:a aac -b:a 160k -ar 48000 -movflags +faststart short.mp4
