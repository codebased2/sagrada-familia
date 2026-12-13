"""Shape the outer strands around the tied hair and pick up the rim of the sun.
Runtime construction file. No new image textures are stored."""
import cv2,numpy as np
from scipy.spatial import cKDTree
from pathlib import Path
p=Path(__file__).resolve().parents[1]
s=np.load(p/'qa/interior/perfil.npz')
ix=s['ix'];pos=s['vs'];uv=s['uv'];nrm=s['nr']
im=cv2.imread(str(p/'guests/scans/30017/30017_w_Vivian_03Hair.jpg'),0)
sub=im[np.clip((len(im)*(1.-uv[:,1])).astype(int),0,len(im)-1),np.clip((im.shape[1]*uv[:,0]).astype(int),0,im.shape[1]-1)]
valid=np.unique(ix[sub>226])
mask=pos[:,2]>1.58
surf=pos[mask];nr=nrm[mask];tree=cKDTree(surf)
g=np.random.default_rng(822715)
def unit(q):return q/np.maximum(np.linalg.norm(q,axis=1,keepdims=True),.00000001)
def near(v):
    d,i=tree.query(v,k=9)
    w=np.exp(-.5*(d/.005)**2)+1e-12
    w=w/np.sum(w,axis=1,keepdims=True)
    h=unit(np.sum(nr[i]*w[:,:,None],axis=1))
    sep=np.einsum('ijk,ijk->ij',nr[i],v[:,None,:]-surf[i])
    offset=(w*sep).sum(axis=1,keepdims=True)
    return v-h*(offset+.00057),h
N=23812
T=12
picks=g.choice(valid,N)
P=pos[picks];n=nrm[picks]
j=g.normal(size=P.shape)*.00282
P=P+j-n*np.sum(n*j,axis=1,keepdims=True)
P,n=near(P)
bun=P[:,1]>.032
tie=np.array([-.022,.039,1.777])
def flow(v,h):
    dir=tie-v
    dir[bun]=np.cross([.296,.792,.547],v[bun]-[-.019,.079,1.7745])
    dir[(~bun)&(v[:,2]<1.663),2]+=.035
    return unit(dir-h*np.sum(dir*h,axis=1,keepdims=True))
t=flow(P,n)
start=P.copy()
radius=g.uniform(.000042,.000105,(N,1))
loose=(g.random((N,1))<.049)
gain=g.uniform(.00026,.00158,(N,1))+loose*g.exponential(.00251,(N,1))
swirl=g.normal(size=(N,1))*(.039+.131*loose)
outliers=g.normal(size=(N,1))*(.00024+.0016*loose)
length=g.uniform(.016,.043,(N,1))*(1.-.437*bun[:,None])
phase=g.uniform(0,np.pi*2,(N,1))
xyz=[];wids=[]
for i,u in enumerate(np.linspace(0,1,T)):
    if i:
        P,n=near(P+t*(length/(T-1)))
        q=flow(P,n)
        t=unit((.64*t+.36*q))
        t=unit(t-n*np.einsum('ij,ij->i',t,n)[:,None])
    wave=np.sin(u*np.pi)
    off=np.minimum(.016,gain)*np.maximum(wave,0)**.648+outliers*u**2*loose-.00131*(1-wave)*(1.-loose*u)
    side=swirl*length*np.sin(u*np.pi+.21*phase)*wave
    xyz.append(P+off*n+side*np.cross(n,t))
    wids.append(radius*(.956-.827*u**2.5))
xyz=np.stack(xyz,axis=1);width=np.stack(wids,axis=1)[:,:,0]
print(xyz.shape,width.shape,np.percentile(width,[0,20,50,90,100]))
np.savez_compressed(p/'qa/interior/cabells.npz',p=xyz.astype('f4'),r=width.astype('f4'))
