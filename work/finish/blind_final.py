from pathlib import Path
import sys,random,subprocess as sp,os
from guio import root
from vitrina import extract
qa=root/'qa'/'mirador_e'
qa.mkdir(exist_ok=True)
output=root.parent/'outputs'
proxy=output/'Casa_de_Llum_X.mp4'
master=output/'Casa_de_Llum_4K.mp4'
r=random.SystemRandom()
times=[r.randrange(i,i+180) for i in range(0,2880,180)]
for i in times:
    extract(master,i+1,qa/f'frame_{i:04d}.jpg')
    print(i,end=' ',flush=True)
print()
assert proxy.is_file() and proxy.stat().st_size < 512000000
sp.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',str(proxy),'-map','0:v','-map','0:a','-c','copy','-map_metadata','-1','-map_chapters','-1','-fflags','+bitexact',str(qa/'clip.mp4')],check=True)
print('OK')
