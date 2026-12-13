import os
from pathlib import Path
import ctypes as ct,sys,json, csv
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
import cv2
from PIL import Image
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares
cv2.setNumThreads(1)
cv2.ocl.setUseOpenCL(False)
ROOT=Path(__file__).parent
NATAL=ROOT/'../../guests/natal'
A=np.load(NATAL/'survey.npz')
v=np.ascontiguousarray(np.load(NATAL/'world.npy'),'f')
f=np.ascontiguousarray(A['f'],'i')
m=np.ascontiguousarray(A['m'],'B')
uv=np.ascontiguousarray(A['uv'],'f')
atlas=np.stack([cv2.imread(str(NATAL/name),0) for name in A['images']])
lib=ct.CDLL(str(ROOT/'surface.dylib'))
lib.raster.argtypes=[ct.c_int]*3+[ct.c_void_p]*5;lib.raster.restype=None
lib.sample_atlas.argtypes=[ct.c_int]*3+[ct.c_void_p]*7;lib.sample_atlas.restype=None
def lowpass(x,s):return cv2.GaussianBlur(x,(0,0),s)
def ptr(a):return a.ctypes.data if a is not None else None
def ray(X,Y,Z,tx=38.,ty=0.,tz=15.,roll=0.):
 c=np.array([X,Y,Z])
 def unit(u):return u/np.linalg.norm(u)
 d=unit(np.array([tx,ty,tz])-c);u=unit(np.cross(d,[0.,0.,1.]));down=unit(np.cross(d,u))
 R=Rotation.from_euler('z',roll,degrees=True)*Rotation.from_matrix(np.array([u,down,d]))
 return np.r_[c,R.as_rotvec()]
def lens(s=27,dx=0,dy=0,k1=0,k2=0):
 return np.r_[s/36.,dx,dy,k1,k2]
def camera(xyz,w,h):
 X,Y,Z,a,b,c,s,dx,dy,k1,k2=xyz
 fp=s*max(w,h)
 O=np.array([X,Y,Z]);R=Rotation.from_rotvec([a,b,c]).as_matrix()
 K=np.array([[fp,0,(w-1.)*.5+dx*max(w,h)],[0,fp,(h-1.)*.5+dy*max(w,h)],[0,0,1.]])
 return O,R,K,np.array([k1,k2,0,0],float)
def project(p,params,w,h):
 O,R,K,D=camera(params,w,h); q=(p-O)@R.T
 xy=q[:,:2]/np.maximum(.01,q[:,2:]);r=(xy**2).sum(1,keepdims=True)
 dx=xy*(1.+r*(D[0]+D[1]*r))
 q[(r[:,0]>3.24)|(q[:,2]<.8),2]=-.1
 return np.column_stack((dx*K[0,0]+K[:2,2],q[:,2]))
def raster(projected,w,h,faces=f,needbary=True):
 p=np.ascontiguousarray(projected,'f');z=np.full((h,w),1.e6,'f');idx=np.full((h,w),-1,'i')
 bary=np.zeros((h,w,2),'f') if needbary else None
 assert faces.dtype==np.int32 and faces.flags['C_CONTIGUOUS']
 lib.raster(w,h,len(faces),ptr(p),ptr(faces),ptr(idx),ptr(z),ptr(bary))
 return idx,z,bary
def sample_atlas(ids,bary,images=atlas):
 out=np.zeros_like(ids,'B')
 assert images.flags['C_CONTIGUOUS'] and images.ndim==3 and images.dtype==np.uint8
 lib.sample_atlas(ids.size,images.shape[2],images.shape[1],ptr(images),ptr(uv),ptr(f),ptr(m),ptr(ids),ptr(bary),ptr(out))
 return out
def points(ids,bary):
 return (v[f[ids]]*np.column_stack((1.-bary.sum(1),bary))[:,:,None]).sum(1)
def photo(n):
 if str(n) in ("Sf_gp", "sfgp"):return ROOT/"previews/sfgp-lg.jpg"
 for p in [ROOT/'masters',ROOT/'sources',ROOT/'../../../outputs/Research/Modern/raw']:
  if (p/(str(n)+'.jpg')).exists():return p/(str(n)+'.jpg')
 raise KeyError(n)
def getimage(n,limit=1800):
 im=Image.open(photo(n));w,h=im.size;s=min(limit/max(w,h),1.)
 im.draft('L',(int(w*s*1.2),int(h*s*1.2)));im=im.convert('L')
 return np.array(im.resize((round(w*s),round(h*s)),Image.Resampling.LANCZOS))
def compare(n,params,width=1200,suffix=''):
 obs=getimage(n,width);h,w=obs.shape
 proj=project(v,params,w,h);idx,z,b=raster(proj,w,h)
 render=sample_atlas(idx,b)
 both=np.hstack([obs,render])
 cv2.imwrite(str(ROOT/f'projections/{n}{suffix}.jpg'),both)
 print(n,both.shape,round((idx>=0).mean(),3))
if __name__=='__main__':
 compare(76779066,np.r_[ray(64,0,2,tz=23),lens(29)],940)
 compare(175879185,np.r_[ray(50,0,2,tz=21),lens(27)],940)
 compare(151714573,np.r_[ray(113,0,2,tz=36),lens(60)],940)
 compare(69767855,np.r_[ray(52,0,2,tz=26),lens(27)],1100)
