"""Architectural diagnosis on the aligned lidar (metres). Local west elevation + horizontal x points south."""
from pathlib import Path
import numpy as np
import cv2
P=Path('geometry/survey')
O=Path('qa/ponent');O.mkdir(exist_ok=True)
xyz=np.loadtxt(next(P.glob('*.xyz')))
u=-xyz[:,1];d=-xyz[:,0]-35.45;z=xyz[:,2]
def scatter(n,x,y,h,m,x0,y1,w,ymax):
 k=17; W=round(w*k);H=round(ymax*k)
 im=np.full((H,W,3),[29,22,17],np.uint8)
 def pix(a,b):return int((a-x0)*k),int((y1-b)*k)
 m=m&(x>x0)&(x<x0+w)&(y>y1-ymax)&(y<y1)
 for i in np.arange(-36,50,2):
  v=(56,54,51)if i%10 else (112,87,66)
  cv2.line(im,pix(i,y1),pix(i,y1-ymax),v)
  cv2.line(im,pix(x0,i),pix(x0+w,i),v)
  if i%4==0:
   cv2.putText(im,str(i),pix(i,y1-ymax+.32),0,.318,(206,169,158),1,16)
   cv2.putText(im,str(i),pix(x0+.2,i),0,.318,(206,169,158),1,16)
 for idx in np.where(m)[0][np.argsort(h[m])]:
  j=np.clip(float(h[idx])*.057,0,1.)
  cv2.circle(im,pix(x[idx],y[idx]),1,(int(193-97*j),int(167+47*j),int(80+158*j)),-1,16)
 cv2.imwrite(str(O/(n+'.jpg')),im)
scatter('passio-elev',u,z,d,(d>2)&(d<20),-26,42,52,44)
scatter('passio-plan',u,-d,z*.45,(d>-9)&(z>.6)&(z<32),-26,8,52,30)
print('returns by floor between 5 and 19m in front of towers')
for i in range(1,24,3):
 m=(z>=i)&(z<i+1.46)&(d>5.6)&(d<19)&(abs(u)<24)
 ub,db=np.histogram2d(np.abs(u[m]),d[m],bins=(24,14),range=[[0,24],[5,19]])[:2]
 print(i,len(u[m]),[(int(a),int(b+5),int(ub[a,b])) for a,b in zip(*np.where(ub>9))][:12])

