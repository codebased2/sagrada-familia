"""Panoramic winding and positions for gold vault tiling, profiles by radius."""
import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
q='qa/coberta/'
def solve(tag,center,res,radii,fit,lo=35,hi=101):
 im=cv2.imread(q+tag+'-photo.jpg').astype('f')
 height=np.load(q+tag+'-d.npy')[:,:,2]
 H,W=im.shape[:2]
 rad=np.linspace(*fit,23)
 theta=np.arange(1024)*np.pi/512
 vx=(np.cos(theta)[None,:]*rad[:,None]*res).astype('f')
 vy=(np.sin(theta)[None,:]*rad[:,None]*res).astype('f')
 lum=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
 def fft(c,detail=False):
  table=cv2.remap(lum,(c[0]+vx).astype("f"),(c[1]+vy).astype("f"),cv2.INTER_LINEAR)
  vals=np.abs(np.fft.rfft(table,axis=1))[:,lo:hi].mean(axis=0)
  if detail:return vals
  return -vals.max()
 pts=[]
 for i in np.linspace(-.421,.421,9):
  for j in np.linspace(-.421,.421,9):
   c=np.array([.5*W+res*(center[0]+i),.5*H+res*(center[1]+j)])
   pts.append((fft(c),c.tolist()))
 opt=minimize(fft,min(pts)[1],method='Nelder-Mead')
 c=opt.x
 fs=fft(c,True)
 print(tag,(c-[W*.5,H*.5])/res,' harmonics ',[(i+lo,round(fs[i])) for i in np.argsort(-fs)[:6]])
 rad=np.linspace(*radii,21)
 vals=cv2.remap(height,(c[0]+res*rad[:,None]*np.cos(theta)).astype('f'),(c[1]+res*rad[:,None]*np.sin(theta)).astype('f'),cv2.INTER_LINEAR)
 v=np.percentile(vals,[2,11,50,90],axis=1)
 print(np.round(np.stack([rad,*v],1),3))
 rad=np.linspace(*radii,351);theta=np.linspace(0,np.pi*.5,737)
 cv2.imwrite(q+tag+'-unwrap.jpg',cv2.remap(im,(c[0]+res*rad[:,None]*np.cos(theta)).astype('f'),(c[1]+res*rad[:,None]*np.sin(theta)).astype('f'),cv2.INTER_LINEAR).astype('uint8'))
solve('key',(-.46,.68),36,(1.84,6.62),(3.14,4.76))
solve('abs',(-.771,-.943),34,(2.23,6.97),(3.44,4.86),24,89)
solve('axis',(-.31,1.116),32,(.223,3.321),(1.431,2.373),22,83)

