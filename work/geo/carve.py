"""Marble portrait studies. Local signed distance fields in metres.
Centrelines support variable radius and either raised or incised tools.
Space is X across, depth toward viewer and Z vertical. Mesh exporter flips
depth into negative Y and checks orientation and connectivity. Uses only the
original numerical descriptions in medina.py. No source mesh required."""
from pathlib import Path
import sys,math,time
import numpy as np
from scipy.ndimage import gaussian_filter,label
from scipy.interpolate import PchipInterpolator
from skimage.measure import marching_cubes
import fast_simplification as simp
from random import Random
from math import cos,sin,pi
DEST=Path('geometry/models/marbre')
DEST.mkdir(parents=True,exist_ok=True)
SIDES=(-1.,1.)
def path(stations,n=21):
 p=np.asarray(stations,dtype=float)
 f=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 return PchipInterpolator(f,p,axis=0)(np.linspace(0.,f[-1],n))
def form(d,a,k):
 if k<=0:np.minimum(d,a,out=d);return
 q=np.maximum(k-np.abs(d-a),0)
 d[:]=np.minimum(d,a)-q*q*(.25/k)
class Blank:
 def __init__(self,n,cell=.016,w=2.66,d=2.111,z0=-.207,h=5.366):
    self.n=n;self.cell=cell
    self.lo=np.float32([-w,-d,z0])
    self.axes=[np.arange(a,b,cell,dtype=np.float32) for a,b in zip(self.lo,[w,max(2.796,d+.711),h])]
    self.d=np.full(tuple(len(a) for a in self.axes),.341,np.float32)
    self.t=time.time()
 def clip(self,lo,hi):
    indices=[slice(max(0,int(math.floor((a-k)/self.cell))),max(0,math.ceil((b-k)/self.cell)+2)) for a,b,k in zip(lo,hi,self.lo)]
    i,j,k=indices
    return self.d[i,j,k],self.axes[0][i,None,None],self.axes[1][None,j,None],self.axes[2][None,None,k]
 def apply(self,part,m,k,cut):
    if cut:
        a=-part.copy();form(a,m,k);part[:]=-a
    else:form(part,m,k)
 def ell(self,p,r,k=.027,cut=False,ry=0.,rx=0.,rz=0.,exp=2.):
    x0,y0,z0=p;rx0,ry0,rz0=r
    ext=np.array(r)+k+.033
    if ry or rx or rz:
        for i,j,a in ((0,2,ry),(1,2,rx),(0,1,rz)):
            b,c=ext[i],ext[j];ext[i]=b*abs(cos(a))+c*abs(sin(a));ext[j]=b*abs(sin(a))+c*abs(cos(a))
    part,x,y,z=self.clip(np.array(p)-ext,np.array(p)+ext)
    x=x-x0;y=y-y0;z=z-z0
    if ry:x,z=x*cos(ry)-z*sin(ry),x*sin(ry)+z*cos(ry)
    if rx:y,z=y*cos(rx)-z*sin(rx),y*sin(rx)+z*cos(rx)
    if rz:x,y=x*cos(rz)-y*sin(rz),x*sin(rz)+y*cos(rz)
    if exp==2:
        sdf=(np.sqrt((x/rx0)**2+(y/ry0)**2+(z/rz0)**2)-1)*min(r)
    else:
        sdf=((np.abs(x/rx0)**exp+np.abs(y/ry0)**exp+np.abs(z/rz0)**exp)**(1./exp)-1)*min(r)
    self.apply(part,sdf,k,cut)
 def line(self,points,k=.019,cut=False,n=0):
    if n:points=path(points,n)
    for a,b in zip(points,points[1:]):
        p=np.array(a[:3]);q=np.array(b[:3]);d=q-p
        ext=max(a[3],b[3])+k+.029
        f,x,y,z=self.clip(np.minimum(p,q)-ext,np.maximum(p,q)+ext)
        dx,dy,dz=map(float,d)
        u,v,w=x-float(a[0]),y-float(a[1]),z-float(a[2])
        t=np.clip((u*dx+v*dy+w*dz)/max(1e-8,float(d@d)),0.,1.)
        h=np.sqrt((u-t*dx)**2+(v-t*dy)**2+(w-t*dz)**2)-(float(a[3])+t*float(b[3]-a[3]))
        self.apply(f,h,k,cut)
 def station(self,keys,k=.061,ex=2.23):
    keys=np.array(keys);R=keys[:,2].max()+k+.09
    m=(keys[:,1]-keys[:,3]).min()-k-.09;M=(keys[:,1]+keys[:,3]).max()+k+.09
    z0=keys[0,0];z1=keys[-1,0]
    f,x,y,z=self.clip((-R,m,z0-k-.05),(R,M,z1+k+.05))
    spline=PchipInterpolator(keys[:,0],keys[:,1:],axis=0)
    C,U,V=spline(np.clip(z.ravel(),z0,z1)).T.astype('f')
    for a in range(0,len(C),32):
        j=slice(a,a+32)
        neck=(np.abs(x/U[j])**ex+np.abs((y-C[j])/V[j])**ex)**(1/ex)
        ff=(neck-1)*np.minimum(U[j],V[j])
        ff=np.maximum(ff,np.maximum(z[:,:,j]-z1,z0-z[:,:,j]))
        form(f[:,:,j],ff,k)
 def polish(self,lower,upper,r=.48):
    i=slice(None);k=slice(max(0,int((lower-self.lo[2])/self.cell)),int((upper-self.lo[2])/self.cell)+1)
    self.d[i,i,k]=gaussian_filter(self.d[i,i,k],r)
 def done(self,target,smooth=.72,z0=0.):
    print(self.n,'Carved in',round(time.time()-self.t,2),flush=True)
    f=gaussian_filter(self.d,(smooth,smooth,smooth))
    a,n=label(f<.0);keep=1+int(np.argmax(np.bincount(a.ravel())[1:]))
    f[(a!=keep)&(a>0)]=.02
    del a
    assert all(np.all(np.take(f,[0,-1],axis=i)>0) for i in range(3)),self.n+' touches edge of block'
    p,idx,n,_=marching_cubes(f,0.,spacing=(self.cell,)*3,allow_degenerate=False,gradient_direction='ascent')
    p+=self.lo
    p[:,1]*=-1.
    P,F=simp.simplify(p.astype('d'),idx.astype('i'),target_count=min(target,len(idx)-2),agg=6)
    # Discard any enclosed chip islands in a deep undercut.
    from scipy import sparse
    edges=sparse.coo_matrix((np.ones(F.size),(F.ravel(),F[:,[1,2,0]].ravel())),shape=(len(P),)*2)
    n,c=sparse.csgraph.connected_components(edges)
    if n>1:
        keep=np.argmax(np.bincount(c))
        mapping=np.cumsum(c==keep)-1
        F=mapping[F[c[F[:,0]]==keep]]
        P=P[c==keep]
    def volume(p,f):
        a,b,c=p[f[:,0]],p[f[:,1]],p[f[:,2]]
        return np.mean(np.einsum('ij,ij->i',a,np.cross(b,c)))
    if volume(P,F)<0:F=F[:,::-1].copy()
    print(self.n,len(P),len(F),np.round(P.min(axis=0),3),np.round(P.max(axis=0),3),'elapsed',round(time.time()-self.t,1),flush=True)
    np.savez_compressed(DEST/(self.n+'.npz'),p=P.astype('f'),f=F.astype('i'))

