"""Retain the free hand from the scan, transplant its reflection to the other wrist.
Stitch a short ring between the meshes along the linen cuff. All scans stay in rest space."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,csgraph
import shutil
home=Path(__file__).resolve().parents[1]/'cast/mesh'
a=np.load(home/'carpenter-character.npz')
v,f,uv=a['v'],a['f'],a['uv']
scale=v[:,2].max()
v/=scale
def components(v,f):
 u,rev=np.unique(np.round(v,5),axis=0,return_inverse=True)
 rev=rev.ravel()
 p=rev[f.ravel()];q=np.roll(p.reshape(-1,3),-1,axis=1).ravel()
 k=np.maximum(u[p,2],u[q,2])<.532
 n,l=csgraph.connected_components(coo_matrix((np.ones_like(p[k]),(p[k],q[k])),shape=(len(u),len(u))),directed=False)
 _,r,s=np.argsort(-np.bincount(l))[:3]
 return l[rev],r,s
l,r,s=components(v,f)
def trim(tris):
 ids,j=np.unique(tris.ravel(),return_inverse=True)
 return v[ids],uv[ids],j.reshape(-1,3)
def boundary(xyz,F):
 u,rev,t=np.unique(np.round(xyz,5),axis=0,return_index=True,return_inverse=True)
 V=t.ravel()[F.ravel()]
 E=np.column_stack([V,np.roll(V.reshape(-1,3),-1,axis=1).ravel()])
 _,j,c=np.unique(np.sort(E,axis=1),axis=0,return_counts=True,return_index=True)
 if (c>2).any():print('Nonmanifold vertices',int(sum(c>2)))
 B=rev[E[j[c==1]]]
 if len(B)==0:return []
 i=int(B[0,0]);mapping=dict(B)
 path=[i]
 for _ in range(len(B)-1):
  path.append(int(mapping[path[-1]]))
 assert len(set(path))==len(path) and mapping[path[-1]]==path[0]
 return path
A,U,P=trim(f[~(l[f]==r).any(axis=1)])
B,V,Q=trim(f[(l[f]==s).all(axis=1)][:,::-1])
B[:,0]*=-1
a=boundary(A,P)[::-1];b=boundary(B,Q)
print('Stitch',len(a),len(b),A[a].min(0),A[a].max(0),B[b].min(0),B[b].max(0))
# Nonintersecting cuff loops, with a soft outward ease.
for v1,k,z0 in [(A,a,.538),(B,b,.527)]:
    u,ind=np.unique(np.round(v1,5),axis=0,return_inverse=True)
    k=np.flatnonzero(np.isin(ind.ravel(),ind.ravel()[k]))
    v1[k,2]=z0+.116*(v1[k,2]-z0)
    v1[k,0]+=.0011
d=np.linalg.norm(B[b]-A[a[0]],axis=1)
i=int(np.argmin(d))
b=b[i:]+b[:i]
# Minimum length triangulation by unrolling the annulus.
a=a+[a[0]];b=b+[b[0]]
na,nb=len(a),len(b)
cost=np.full((na,nb),1e6);cost[0,0]=0.
prev=np.zeros((na,nb),bool)
for i,x in enumerate(a):
 for j,y in enumerate(b):
    if i+j==0:continue
    q1=cost[i-1,j] if i else 1e6
    q2=cost[i,j-1] if j else 1e6
    cost[i,j]=min(q1,q2)+np.linalg.norm(A[x]-B[y])**2
    prev[i,j]=q1<q2
T=[]
v=np.vstack((A,B))
while i+j:
    if prev[i,j]:
        T.append([a[i-1],a[i],len(A)+b[j]])
        i-=1
    else:
        T.append([a[i],len(A)+b[j],len(A)+b[j-1]])
        j-=1
# Vertex duplication at the sewn cuff preserves the respective UV islands.
tt=np.unique(np.ravel(T))
T2=np.searchsorted(tt,T)+len(v)
v=np.vstack([v,v[tt]])
F=np.vstack([P,Q+len(A),T2]).astype('i')
# Sample the adjacent shirt, outside the hand seams.
J=U[a[0]]+np.column_stack((v[tt,0]+.177,v[tt,2]-.53))*.063
uv=np.vstack([U,V,J]).astype('f')
assert len(boundary(v,F))==0
print('Triangulated and closed',len(F))
np.savez_compressed(home/'mestre.npz',v=(v*scale).astype('f'),uv=uv,f=F)
shutil.copyfile(home/'carpenter-character.jpg',home/'mestre.jpg')

