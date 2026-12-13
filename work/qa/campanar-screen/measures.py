from pathlib import Path
exec(Path("select_samples.py").read_text().split("sheet('random'")[0])
import numpy as np
arr=np.frombuffer(data,np.uint8).reshape(-1,h,w,3).astype(np.int16)
out=Image.new('RGB',(w*2,390))
d=ImageDraw.Draw(out)
for i in range(407,527):
   x=(i-407)*10+8
   out.paste(m(i).crop((30,0,40,342)),(x,18))
   if i%5==0:
       d.text((x,0),str(i),fill='white')
       d.text((x,361),str(i),fill='white')
for y in range(50,302,50):
    for x in range(0,1200,10):
        d.point((x+8,y+18),fill='yellow')
    d.text((0,y+18),str(y),fill='yellow')
out.save('left-slit.png')
sheet('hoist',range(431,443),4,268,480,lambda i:m(i).crop((410,43,577,342)))
sheet('last-towers',range(509,525),4,340,460,lambda i:m(i).crop((210,20,380,250)))
f=open('crown.csv','w')
print('frame,x,y,nPixels',file=f)
for i in range(480,507):
   x0,y0= (170,31) if i<=491 else (210,30)
   x1,y1= (245,140) if i<=491 else (266,95)
   pr=arr[i-397,y0:y1,x0:x1]
   r,g,b=pr[:,:,0],pr[:,:,1],pr[:,:,2]
   yy,xx=np.nonzero(((r-g)>49)&((r-b)>64)&(r>130))
   if len(xx):
       print(f'{i},{np.median(xx)+x0},{np.median(yy)+y0},{len(xx)}',file=f)
f.close()
