"""Local diagnostics for rigging and architectural surveys. Rasterize real vertices from a new view."""
import ctypes as C
from pathlib import Path
import numpy as np,cv2
here=Path(__file__).resolve().parent
dll=C.CDLL(str(here/'tri.dylib'))
run=dll.tri_perspective
run.argtypes=[C.c_int,C.c_int,C.c_int]+[C.c_void_p]*5+[C.c_int]
run.restype=None
def zbuffer(v,f,w,h,p=False):
    xyz=np.ascontiguousarray(v,np.float32);idx=np.ascontiguousarray(f,np.int32)
    d=np.empty((h,w),'f');a=np.empty((h,w),'i');weights=np.zeros((h,w,3),'f')
    run(w,h,len(idx),*[o.ctypes.data for o in (xyz,idx,a,d,weights)],int(p))
    return a,d,weights
def draw(xyz,f,uv,material,images,W,H,p=False,grey=77):
    idx,d,b=zbuffer(xyz,f,W,H,p)
    hit=idx>=0;px=idx[hit]
    if uv.ndim==3:coords=uv[px]
    else:coords=uv[f[px]]
    uv=np.einsum('ijk,ij->ik',coords,b[hit])
    uv=(uv*[1.,-1.]+[0.,1.])%1.
    m=material[px]
    pix=np.empty((len(px),3),'B')
    for j,img in enumerate(images):
        if not isinstance(img,np.ndarray):img=cv2.imread(str(img))
        inds=np.flatnonzero(m==j)
        for k in range(0,len(inds),28000):
            r=inds[k:k+28000];c=uv[r]*img.shape[1::-1]-.5
            pix[r]=cv2.remap(img,c.astype('f')[:,None,:],None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).reshape(-1,3)
    out=np.full((H,W,3),grey,'B');out[hit]=pix
    return out
def ortho(a,imgs,at=(0,0,0),angles=[-1.5708,0,1.5708],W=521,H=522,ppm=256,v=None,view=-1, **opts):
 if v is None:v=a['v']
 v=v-np.asarray(at)
 g=[]
 for alpha in angles:
    u=np.cos(alpha);s=np.sin(alpha)
    xyz=np.stack([W*.5+(u*v[:,0]+s*v[:,1])*ppm,H*.5-v[:,2]*ppm,-s*v[:,0]+u*v[:,1]],-1)
    g.append(draw(xyz,a['f'],a['uv'],a['m'],imgs,W,H,**opts))
 return np.hstack(g)
def cast(name='mestre'):
 a=dict(np.load(here.parent/'cast/mesh'/(name+'.npz')))
 a['m']=np.zeros(len(a['f']),'B')
 a['v']/=a['v'][:,2].max()
 return a,[here.parent/'cast/mesh'/(name+'.jpg')]
def source(name):
 p=here/name
 a=dict(np.load(p/'survey.npz'))
 return a,[p/str(x) for x in a['images']]
def image(label,data):
 cv2.imwrite(str(here.parent/'qa'/(label+'.jpg')),data,[cv2.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
 a,im=source('foreman')
 v=a['v'];lower=v[v[:,2]>6.]
 print('head',lower.min(0),lower.max(0),np.mean(lower,axis=0))
 image('foreman',ortho(a,im,at=(.42,-.28,3.916),ppm=67,W=486,H=511))
 image('mestre',ortho(*cast('mestre'),at=(0,0,.876),ppm=1433,W=413,H=486))

