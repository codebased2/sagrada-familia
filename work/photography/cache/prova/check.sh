set -eu
F=../qa/ProvaF.mp4
ffprobe -loglevel error -show_entries stream=width,height,duration,nb_frames,r_frame_rate "$F"
ffmpeg -loglevel error -i "$F" -vf "select='between(n,30,53)',scale=360:-2,tile=4x6:padding=3:color=black" -frames:v 1 -q:v 1 -y cache/prova/sequence.jpg
ffmpeg -loglevel error -i "$F" -vf "select='between(n,48,69)*not(mod(n-49,2))',crop=130:270:416:110,tile=6x2:padding=3:color=black" -frames:v 1 -q:v 1 -y cache/prova/rope.jpg
ffmpeg -loglevel error -i "$F" -vf "select='between(n,30,68)*not(mod(n-30,3))',crop=260:116:151:0,tile=4x4:padding=3:color=black" -frames:v 1 -q:v 1 -y cache/prova/hands.jpg
