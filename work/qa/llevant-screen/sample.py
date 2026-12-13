import subprocess as sp
from PIL import Image, ImageDraw
from pathlib import Path
import sys
clips=[(71,93,'X02'),(94,116,'X02'),(186,206,'X03')]
selected=[72,77,102,115,193,194]
def framepath(n):
    return f'frame{n:04}.png'
def clipfile(a,b,s):
    return f'../../edit/{s}/{a:04}-{b:04}.mp4'
def extract():
    for a,b,s in clips:
        sel='+'.join(f'eq(n\\,{n-a})' for n in selected if a<=n<=b)
        cmd=['nice','-n','12','ffmpeg','-v','error','-nostdin','-threads','1','-filter_threads','1','-i',clipfile(a,b,s),'-vf',f'select={sel},scale=in_color_matrix=bt709,format=rgb24','-fps_mode','passthrough','-threads','1','-f','rawvideo','-']
        p=sp.Popen(cmd,stdout=sp.PIPE)
        for n in selected:
            if a<=n<=b:
                im=Image.frombytes('RGB',(3840,2160),p.stdout.read(3840*2160*3))
                im.save(framepath(n),compress_level=1)
                im.resize((1280,720),Image.Resampling.LANCZOS).save(f'view{n}.jpg',quality=94)
        assert p.wait()==0
if __name__=='__main__': extract()
