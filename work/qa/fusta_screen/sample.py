import random,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
r=random.Random(2439234202)
s=sorted(r.sample(range(69),6))
b=[r.randint(0, 13),r.randint(23,36),r.randint(46,59)]
d=Path('qa/fusta_screen')
for n,c in [(x, 10) for x in b]+[(x,1) for x in s if not any(y<=x<y+10 for y in b)]:
 subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-ss','%.8f'%(n/24),'-i','qa/Fusta.mp4','-frames:v',str(c),'-start_number',str(94+n),'-threads','2',str(d/'f%03d.png')],check=True)
def tile(frames,cols,w,h,name):
 out=Image.new('RGB',(cols*w,(len(frames)+cols-1)//cols*h))
 for i,n in enumerate(frames):
  im=Image.open(d/('f%03d.png'%(94+n))).resize((w,h))
  draw=ImageDraw.Draw(im)
  draw.rectangle((0,0,36,21),fill='black')
  draw.text((5,4),str(n+94),fill='white')
  out.paste(im,(i%cols*w,i//cols*h))
 out.save(d/(name+'.jpg'),quality=95,subsampling=0)
tile(s,2,640,360,'stills')
for a in b: tile(range(a,a+10),2,512,288,'burst'+str(a+94))
