from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, subprocess, random
d=Path(__file__).resolve().parent
w=d.parent.parent
rng=random.Random(17048)
frames=sorted(rng.sample(range(397,527),9))
clips=[rng.randint(a,b-10) for a,b in [(397,428),(429,460),(461,492),(493,526)]]
def decode():
 raw=subprocess.check_output(['ffmpeg','-v','error','-hwaccel','none','-i',str(w/'qa/GarsaAB.mp4'),'-pix_fmt','rgb24','-f','rawvideo','-'])
 return np.frombuffer(raw,dtype=np.uint8).reshape(130,378,672,3)
def board(data,cols,sz,title,name):
 W,H=sz
 sheet=Image.new('RGB',(cols*(W+6)+6,((len(data)+cols-1)//cols)*(H+30)+52),'#182123')
 dr=ImageDraw.Draw(sheet)
 ft=ImageFont.load_default(size=16)
 dr.text((9,10), title, '#FFD094',font=ImageFont.load_default(size=20))
 for idx,(f,img) in enumerate(data):
  x=6+(idx%cols)*(W+6); y=48+(idx//cols)*(H+30)
  sheet.paste(img.resize(sz,Image.Resampling.LANCZOS),(x,y))
  dr.text((x+3,y+H+2),f'{f:04d}' if isinstance(f,int) else f,'#EEF3F4',font=ft)
 sheet.save(d/name,quality=92,subsampling=0,optimize=True)
if __name__=='__main__':
 arr=decode()
 board([(f,Image.fromarray(arr[f-397])) for f in frames],3,(480,270),'Garsa   /   Seed 17048   /   9 random frames   /   24 fps   /   proxy','01-random.jpg')

 def proxy(i,box):
  return (i,Image.fromarray(arr[i-397]).crop(box))
 board([proxy(i,(190,0,540,378)) for i in range(397,409)],4,(350,378),'Garsa   /   Arrival of the load   /   consecutive exposures at 24 fps   /   native proxy crop','02-lift.jpg')
 board([proxy(i,(127,58,448,378) if i < 419 else (64,0,385,320)) for i in [415,416,417,418,419,420,421,422,445,446,447,448,450,451,452,453]],4,(321,320),'Garsa   /   Top of the left tower   /   consecutive exposures within each row   /   native proxy crop','03-scaffold.jpg')
 board([proxy(i,(320,90,672,370)) for i in [497,498,499,500,504,505,506,507]],4,(352,280),'Garsa   /   Background changes   /   right of the towers   /   native proxy crop','04-parcels.jpg')
 def still(i,box):
  return (i,Image.open(w/f'render/NadalAB/{i:04}.jpg').crop(box))
 board([still(404,(307,137,837,497)),still(409,(300,151,830,511)),still(420,(34,0,564,360)),still(465,(480,189,1010,549)),still(480,(163,98,693,458)),still(526,(590,270,1120,630))],2,(530,360),'Garsa   /   Hand, support, gantry, crown, city   /   native 1120 x 630 still crops','05-stills.jpg')
 ranges=[(411,421,(146,45,482,341)),(435,445,(120,0,456,296)),(476,486,(149,61,485,357)),(516,526,(166,22,502,318))]
 board([proxy(i,box) for a,b,box in ranges for i in (a,a+3,b-3,b)],4,(336,296),'Garsa   /   Four sampled intervals   /   first, fourth, eighth and eleventh exposures   /   native proxy crops','06-clips.jpg')
