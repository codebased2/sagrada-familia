from pathlib import Path
from PIL import Image,ImageDraw
d=Path('qa/fusta_screen')
def detail(start,box,name,cols=2,scale=1):
 w=int((box[2]-box[0])*scale)
 h=int((box[3]-box[1])*scale)
 out=Image.new('RGB',(cols*w,(10+cols-1)//cols*h))
 for i,n in enumerate(range(start,start+10)):
  im=Image.open(d/('f%03d.png'%n)).crop(box).resize((w,h))
  draw=ImageDraw.Draw(im)
  draw.rectangle((0,0,36,21),fill='black')
  draw.text((5,4),str(n),fill='white')
  out.paste(im,(i%cols*w,i//cols*h))
 out.save(d/(name+'.jpg'),quality=95,subsampling=0)
detail(124,(0,0,500,255),'crane')
detail(124,(525,277,938,520),'centering')
detail(151,(220,370,760,760),'mound',scale=0.8)
detail(151,(385,222,970,545),'ceiling')
detail(105,(172,225,420,565),'deck',cols=5)
detail(105,(730,385,1300,735),'workers',scale=0.84)
detail(151,(0,100,258,365),'yard',cols=5)
