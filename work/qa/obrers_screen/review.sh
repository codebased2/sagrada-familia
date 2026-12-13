#!/bin/sh
set -eu
cd "$(dirname "$0")"
ffmpeg -loglevel error -y -i ../AO04a.mp4 -fps_mode passthrough -start_number 270 frame_%03d.png
python3 sample.py
for burst in A B
do
    if [ "$burst" = A ]; then start=276; else start=297; fi
    ffmpeg -loglevel error -y -framerate 24 -start_number "$start" -i frame_%03d.png -frames:v 12 -pix_fmt yuv420p -c:v libx264 -crf 12 -movflags +faststart "burst_${burst}.mp4"
    ffprobe -loglevel error -show_entries stream=nb_frames,duration,r_frame_rate "burst_${burst}.mp4"
done
