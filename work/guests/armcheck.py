from retarget import *
from glob import glob
names=[]
for path in sorted(D.glob('*.npz')):
 n=path.stem
 if 'head' in n:continue
 v,f=body(n);u,inv=np.unique(np.round(v,4),axis=0,return_inverse=True)
 p=inv.ravel()[f.ravel()];q=inv.ravel()[np.roll(f,1,axis=1).ravel()];x,y,z=u.T
 th=.661
 k=(z<th)&(z>.337);j=k[p]&k[q]
 gg=coo_matrix((np.ones(j.sum()),(p[j],q[j])),shape=(len(x),len(x)))
 m,L=csgraph.connected_components(gg,directed=False)
 A=[u[L==a] for a,i in enumerate(np.bincount(L).tolist()) if i>71 and z[L==a].max()>.63 and z[L==a].min()<.555]
 if len(A)>1:
    names.append(n)
    print(n,[np.round(b.mean(0)*100).astype('i').tolist()for b in A])
if names:views(names[:10],'freebody',295)
