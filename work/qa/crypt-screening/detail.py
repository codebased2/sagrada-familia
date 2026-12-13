import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path("qa/crypt-screening")
for name,start,end in [('PeoW',71,116),('MargesS',186,269)]:
 cap=cv2.VideoCapture('qa/'+name+'.mp4');frames={}
 for k in range(start,end+1):
  ok,bgr=cap.read()
  if not ok: break
  frames[k]=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
 cap.release()
 def crop(ids,tag,nc,box,scale):
  w=(box[2]-box[0])*scale; h=(box[3]-box[1])*scale
  total=Image.new('RGB',(nc*w,((len(ids)+nc-1)//nc)*(h+19)),(20,20,20))
  pen=ImageDraw.Draw(total)
  for i,num in enumerate(ids):
   frame=frames[num].crop(box)
   x,y=i%nc*w,i//nc*(h+19)
   total.paste(frame.resize((w,h),Image.Resampling.LANCZOS),(x,y))
   pen.text((x+5,y+h+2),str(num),fill=(255,255,255),font=ImageFont.load_default(14))
  total.save(out/f'{name}-{tag}.png')
 if name=='PeoW':
  crop(range(108,117),'rear',3,(216,5,503,118),2)
  crop(range(89,101),'work',3,(230,95,465,313),2)
  crop(range(79,91),'lift',3,(209,76,479,320),2)
  for i in range(108,117):
   ary=np.array(frames[i].crop((216,5,503,118)))
   binary=(ary.max(axis=2)<12).astype("uint8");print(i,binary.sum(),cv2.connectedComponentsWithStats(binary)[2][1:,-1].max(initial=0))
 else:
  crop(range(188,200),'crane',3,(160,41,451,235),2)
  crop(range(246,258),'tower',3,(185,24,440,227),2)
  crop(range(211,223),'booms',3,(196,19,481,187),2)
