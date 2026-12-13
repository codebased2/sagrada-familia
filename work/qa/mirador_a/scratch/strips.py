from PIL import Image,ImageDraw
import numpy as np, subprocess
sheets={
 'contact':(range(48,98,3), (300,310,1270,840),430,4),
 'rise':(range(98,147,2),(370,140,1030,800),320,5),
 'arc':(range(146,202,3),None,410,4),
 'vault':(range(210,274,2),(300,160,1290,690),380,4),
 'edit':(range(291,303),None,400,3),
 'scaf':(range(304,398,3),None,394,4),
 'end':(range(404,441,3),None,540,3),
 'dates':(range(0,441,5),(60,42,345,150),200,9),
}
items={k:[] for k in sheets}
p=subprocess.Popen('ffmpeg -v error -threads 4 -i clip.mp4 -an -f rawvideo -pix_fmt rgb24 -'.split(), stdout=subprocess.PIPE)
for n in range(441):
 f=Image.frombytes("RGB",(1536,864),p.stdout.read(1536*864*3))
 for k,(ns,c,w,count) in sheets.items():
  if n not in ns:continue
  g=f.crop(c) if c else f
  g=g.resize((w, round(w*g.height/g.width)))
  d=ImageDraw.Draw(g)
  d.rectangle([0,0,24,13],fill='black')
  d.text((0,0),str(n),fill='white')
  items[k].append(g)
 for a,b in [(53,55),(72,74),(88,89),(107,109),(118,120),(127,129),(416,418),(439,440)]:
  if a<=n<=b: f.save('scratch/test%d.jpg'%n,quality=92)
p.wait()
for k,g in items.items():
 cols=sheets[k][3];w,h=g[0].size;out=Image.new("RGB",(cols*w,h*((len(g)+cols-1)//cols)))
 for i,t in enumerate(g):out.paste(t,(i%cols*w,i//cols*h))
 out.save("scratch/"+k+".jpg", quality=92)
