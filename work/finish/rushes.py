"""Blind selections from a reference copy. Random stratified time windows."""
import os,json,random,subprocess as sp,sys
from pathlib import Path
directory=Path(sys.argv[1]);source=Path(sys.argv[2]);at=int(sys.argv[3]);stop=int(sys.argv[4])
directory.mkdir(parents=True,exist_ok=True)
r=random.SystemRandom()
n=int(sys.argv[5]) if len(sys.argv)>5 else 8
frames=sorted([r.randrange(at+round((stop-at)*i/n),at+round((stop-at)*(i+1)/n)) for i in range(n)])
name=directory/'clip.mp4'
ff=['ffmpeg','-nostdin','-loglevel','error','-y','-threads','4']
start=at;size=stop-at
sp.run(ff+['-ss',str(start/24),'-t',str(size/24),'-i',str(source),'-map','0:v:0','-map','0:a:0?','-map_metadata','-1','-map_chapters','-1','-filter_threads','4','-vf','scale=1536:864:in_color_matrix=bt709:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p','-c:v','libx264','-threads','5','-preset','veryfast','-crf','14','-c:a','aac','-b:a','256k','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-fflags','+bitexact',str(name)],check=True)
for i in frames:
    sp.run(ff+['-ss',str(i/24),'-i',str(source),'-frames:v','1','-filter_threads','2','-vf','scale=2240:1260:in_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuvj444p','-q:v','1','-threads','2','-map_metadata','-1',str(directory/('frame_%04d.jpg'%(i-start)))],check=True)
print(str(directory.resolve()),frames,flush=True)

