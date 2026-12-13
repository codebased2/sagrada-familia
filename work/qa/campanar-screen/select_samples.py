from pathlib import Path
from random import Random
from PIL import Image,ImageDraw
import json,subprocess
seed=0x2F07691
rng=Random(seed)
stills=sorted(int(p.stem) for p in Path('../../render/NadalAF').glob('*.jpg') if 397<=int(p.stem)<=526)
s=sorted(rng.sample(stills,8))
frames=sorted(rng.sample(range(397,527),12))
a,b=rng.randint(397,461-23),rng.randint(462,526-23)
sample=dict(seed=seed,stills=s,frames=frames,windows=[[a,a+23],[b,b+23]],ending=[503,526])
print(sample)
Path('samples.json').write_text(json.dumps(sample,indent=2))
print("still sizes:",set(Image.open(f'../../render/NadalAF/{i:04d}.jpg').size for i in stills))
data=subprocess.check_output(['nice','-n','14','ffmpeg','-hide_banner','-loglevel','error','-threads','1','-filter_threads','1','-i','../GarsaAF.mp4','-f','rawvideo','-pix_fmt','rgb24','-'])
w,h=608,342
def m(i):
   return Image.frombytes('RGB',(w,h),data[(i-397)*w*h*3:(i-396)*w*h*3])
def sheet(k,ns,c,w,h,source):
   out=Image.new('RGB',(w*c,((len(ns)+c-1)//c)*(h+18)))
   d=ImageDraw.Draw(out)
   for n,i in enumerate(ns):
       x=(n%c)*w
       y=(n//c)*(h+18)
       out.paste(source(i).resize((w,h)),(x,y+18))
       d.text((x+3,y+1),f'{i}   {(i-397)/24:.3f}s', fill='white')
   out.save(f'{k}.jpg',quality=96,subsampling=0)
sheet('random',frames,3,w,h,m)
sheet('random-stills',s,2,800,450,lambda i:Image.open(f'../../render/NadalAF/{i:04d}.jpg'))
for i in [a,a+12,b,b+12,503,515]:
    sheet(f'motion-{i}-{i+11}',range(i,i+12),3,w,h,m)
