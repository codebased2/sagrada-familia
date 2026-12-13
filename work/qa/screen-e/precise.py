from sample import *
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import uniform_filter
ims=list(source())
exec(open('track.py').read())
p=np.array([[1080.,601.],[1049.,725.],[320.,515.],[286.,623.],[434.,475.],[880.,480.],[366.,450.],[1105.,510.]])
out={}
for dr,lim in [(1,71),(-1,38)]:
 q=p.copy();out[42]=q.copy()
 for k in range(42+dr,lim,dr):
  for j in range(len(p)):
   ds,c=step(mat[k-dr-1],mat[k-1],*q[j],radius=21,m=16)
   if c<.5: print('low',k,j,c)
   q[j]+=ds
  out[k]=q.copy()
print('frame yRStone yRTim yLStone yLTim dL dR xleftropeoffset xrightropeoffset ')
for k in sorted(out):
 q=out[k]
 print(k,' '.join(f'{a:.1f}' for a in [q[0,1],q[1,1],q[2,1],q[3,1],q[2,1]-q[3,1],q[0,1]-q[1,1],q[4,0]-q[6,0],q[5,0]-q[7,0]]))
