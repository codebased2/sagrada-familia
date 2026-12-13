#!/bin/zsh
set -eu
cd "$0:A:h:h"
scene=$1
seq=$2
first=$3
last=$4
size=${5-960}
samples=${6-8}
./src/bl render "$scene" "$seq" "$first:$last" "$size" "$samples" jpg > "logs/$seq" 2>&1 || { tail -14 logs/$seq; exit 1; }
ffmpeg -loglevel error -y -framerate 24 -start_number "$first" -i "render/$seq/%04d.jpg" -frames:v "$((last-first+1))" -vf 'crop=trunc(iw/2)*2:trunc(ih/2)*2' -c:v libx264 -preset medium -pix_fmt yuv420p -crf 15 -movflags +faststart "qa/$seq.mp4"
ffprobe -v error -show_entries stream=duration,width,height,nb_frames -of compact "qa/$seq.mp4"
