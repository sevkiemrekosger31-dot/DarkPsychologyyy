#!/usr/bin/env bash
set -euo pipefail
g++ -O3 -std=c++17 paint.cc -o output/paint -l:librsvg-2.so.2 -l:libcairo.so.2 -l:libgobject-2.0.so.0
cat portrait.js lens.js drama.js >output/play.cjs
cd output
node play.cjs 0 "$1" | ./paint 1080 | ffmpeg -v error -nostdin -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 30 -i pipe:0 -i "$2" -vf "ass=captions.ass,format=yuv420p" -map 0:v:0 -map 1:a:0 -c:v libx264 -threads 4 -preset veryfast -crf 18 -maxrate 9M -bufsize 12M -c:a aac -b:a 160k -ar 48000 -movflags +faststart short.mp4
