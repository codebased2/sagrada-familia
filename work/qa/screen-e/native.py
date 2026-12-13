from sample import source,sheet
from pathlib import Path
takes=[(15,1040,350,1024,768),(32,400,700,960,920),(42,1880,1280,1260,840),(48,2040,1390,1152,720),(55,2040,1390,1152,720),(68,2040,1390,1152,720),(68,540,0,940,660),(68,250,1240,1180,680),(68,1200,450,1024,875)]
for file in sorted(Path('../../edit/K01').glob('????-????.mp4')):
 start,last=map(int,file.stem.split('-'))
 subset=[f for f in sorted(set(row[0] for row in takes)) if start<=f<=last]
 print(file,subset,flush=True)
 vf="select='"+'+'.join(f'eq(n,{i-start})' for i in subset)+"'"
 import subprocess
 with subprocess.Popen(['ffmpeg','-v','error','-hwaccel','none','-i',str(file),'-vf',vf,'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE) as p:
  from PIL import Image
  for f in subset:
   im=Image.frombytes('RGB',(3840,2160),p.stdout.read(3840*2160*3))
   for fr,x,y,w,h in takes:
    if f==fr:im.crop((x,y,x+w,y+h)).save(f'n{f}_{x}.png')
