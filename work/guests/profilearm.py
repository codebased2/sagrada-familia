from retarget import *
n='woman-in-sweater'
v,f=body(n);u,inv=np.unique(np.round(v,4),axis=0,return_inverse=True)
p=inv.ravel()[f.ravel()];q=inv.ravel()[np.roll(f,1,axis=1).ravel()];x,y,z=u.T
for th in (.734,.686,.624,.565,.521,.464):
 k=(z<th)&(z>.35)
 j=k[p]&k[q]
 g=coo_matrix((np.ones(j.sum()),(p[j],q[j])),shape=(len(x),len(x)))
 m,L=csgraph.connected_components(g,directed=False)
 print('below',th,[(i, np.round(u[L==a].min(0)*100).astype(int).tolist(),np.round(u[L==a].max(0)*100).astype(int).tolist()) for a,i in enumerate(np.bincount(L).tolist()) if i>42][:8])
