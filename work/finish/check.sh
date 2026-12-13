#!/bin/zsh
set -euo pipefail
cd "$0:A:h:h"
w=$1
h=$((w*9/16))
time ffmpeg -loglevel error -threads 4 -i edit/K13/1264-1277.mp4 -filter_threads 4 -vf "scale=$w:$h:in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=rgb48le" -f rawvideo -threads 2 - |apps/temps "$w" "$h" 1264 1277 qa/474.txt |ffmpeg -loglevel error -y -filter_threads 4 -threads 2 -f rawvideo -s "${w}x${h}" -pix_fmt rgb48le -framerate 24 -i - -vf 'scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=p010le' -c:v hevc_videotoolbox -profile:v main10 -b:v 105M -allow_sw 0 -prio_speed 0 -tag:v hvc1 -g 24 -colorspace bt709 -color_primaries bt709 -color_trc iec61966-2-1 qa/cut/Apple${w}.mp4
