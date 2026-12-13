from sample import *
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import uniform_filter
ims=list(source())
sheet([(i,ims[i-1].crop((690,515,1210,785))) for i in range(44,62)],3,(520,270),'land.jpg')
sheet([(i,ims[i-1].crop((200,480,640,735))) for i in range(44,62)],3,(440,255),'landL.jpg')
sheet([(i,ims[i-1].crop((220,0,975,210))) for i in range(48,71,2)],2,(755,210),'slack.jpg')
sheet([(i,ims[i-1].crop((1190,0,1440,300))) for i in range(33,53)],5,(250,300),'gait.jpg')
def step(src,dst,x,y,radius=30,m=18):
 x,y=round(x),round(y)
 a=radius
 tpl=src[y-a:y+a+1,x-a:x+a+1].copy()
 crop=dst[y-a-m:y+a+m+1,x-a-m:x+a+m+1]
 tpl-=tpl.mean()
 size=2*a+1
 xc=fftconvolve(crop,tpl[::-1,::-1],mode='valid')
 var=uniform_filter(crop**2,size)-uniform_filter(crop,size)**2
 norms=np.sqrt(np.maximum(1,var[a:-a,a:-a])*np.sum(tpl**2))*size
 cost=xc/norms
 iy,ix=np.unravel_index(np.argmax(cost),cost.shape)
 def vertex(line,j):
  if j==0 or j>=len(line)-1:return 0
  return (line[j-1]-line[j+1]) / (2*(line[j-1]-2*line[j]+line[j+1]))
 return np.array((ix-m+vertex(cost[iy],ix),iy-m+vertex(cost[:,ix],iy))), cost[iy,ix]
mat=[np.asarray(im.convert('L'),dtype=np.float32) for im in ims]
p=np.array([[365.,449.],[1105.,510.],[317.,629.],[1050.,722.],[200.,525.],[681.,417.],[720.,679.]])
out={}
for dr,lim in [(1,71),(-1,0)]:
 q=p.copy();out[42]=q.copy()
 for k in range(42+dr,lim,dr):
  for j in range(len(p)):
   if k<35 and j in [3,6]:continue
   if k<15 and j in [2,4]:continue
   ds,c=step(mat[k-dr-1],mat[k-1],*q[j])
   if c<.5:print('low',k,j,c)
   q[j]+=ds
  out[k]=q.copy()
print('frame xL,yL,xR,yR,leftwood y,rightwood y,block-motion relative to left/right wood, midpoint y, mortar y')
for k in sorted(out):
 q=out[k]
 print(k, ' '.join(f'{a:6.1f}' for a in [*q[0],*q[1],q[2,1],q[3,1],q[0,1]-q[2,1],q[1,1]-q[3,1],q[5,1],q[6,1]]))
