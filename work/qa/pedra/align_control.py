"""Independent, optional church-axis correction estimated from 2017 survey and airborne 2022 samples.
No source-file changes, no Blender dependency. Writes only research data within this folder.
"""
from projectset import *
from scipy.spatial import cKDTree
import resource
origin=np.array([37.,0.,20.])
q0=np.load('../../guests/survey.npy')
def crop(P,lo=34.,hi=44.65,zlo=4.,zhi=37.86,ylim=19.31):
 x,y,z=P.T
 return np.ascontiguousarray(P[(x>lo)&(x<hi)&(np.abs(y)<ylim)&(z>zlo)&(z<zhi)],float)
def params(a):
 return Rotation.from_rotvec(a[:3]).as_matrix(),a[3:6],1.+a[6]
def transform(P,a):
 R,t,s=params(a)
 return ((P-origin)@R.T)*s+origin+t
def inv_transform(P,a):
 R,t,s=params(a)
 return ((P-origin-t)@R)/s+origin
def sampled(count=740000):
 p=v[f]
 n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
 A=np.linalg.norm(n,axis=1).astype(float)
 n=n/np.maximum(1.e-8,A[:,None])
 rng=np.random.default_rng(93310)
 fc=rng.choice(len(f),size=count,p=A/A.sum())
 a,b=rng.uniform(size=(2,count,1));m=(a+b)>1.
 a[m]=1.-a[m];b[m]=1.-b[m]
 P=(1.-a-b)*p[fc,0]+a*p[fc,1]+b*p[fc,2]
 ok=(P[:,0]>31.)&(abs(P[:,1])<20.8)&(P[:,2]>1.65)
 return P[ok],n[fc[ok]]
def distance(p,q,tree,a,cut=1.78):
 r=inv_transform(q,a)
 d,i=tree.query(r,distance_upper_bound=cut)
 keep=d<cut
 return d,i,keep
def solve(p,n,q,tree,start,fscale=.09,iterations=32,mode='hybrid',debug=False):
 a=start.copy()
 for j in range(iterations):
  cut=1.55-(.96*j/(iterations-1))
  sigma=.129*(1.-j/(iterations-1))+fscale
  d,i,ok=distance(p,q,tree,a,cut)
  x=p[i[ok]];y=q[ok]
  correction=.59 if mode=='hybrid' else .1
  w=1./np.sqrt(1.+(d[ok]/sigma)**2)
  no=n[i[ok]]@params(a)[0].T if n is not None else None
  def fn(b):
   e=transform(x,b)-y
   # one robust step based on full Euclidean residual at current nearest correspondence
   E=e*w[:,None]
   if no is None:return E.ravel()
   return np.r_[correction*E.ravel(),np.sum(E*no,axis=1)]
  b=least_squares(fn,a,max_nfev=6,ftol=2.e-6,xtol=2.e-7).x
  if debug and j%5==0:print(j,len(x),b,np.percentile(d[ok],[25,50,75]))
  if np.linalg.norm(b-a)<.000042:break
  a=b
 return a
def metrics(tree,q,a):
 d=tree.query(inv_transform(q,a),distance_upper_bound=2.01)[0]*(1.+a[-1])
 l=np.clip(d,0.,2.)
 return np.r_[np.percentile(l,[25,50,75]),np.mean(np.minimum(l,.75)),np.mean(l<.12),np.mean(l<.25),np.mean(l<.5)]
def alt(name,register,q,t0,t1,a,show=False):
 r=metrics(t0,q,a);e=metrics(t1,qhi,a)
 print(name,register,'T',np.round(a,5),'low',np.round(r,4),'high',np.round(e,4),flush=True)
 if show:
  for z in np.arange(3.,37.,4.):
   k=q[(q[:,2]>=z)&(q[:,2]<z+4)]
   print('  z',z,metrics(t0,k,a).round(3))
 return r,e
def upperpoints():
 a=np.load(T/'consensus39.npz');P=a['P'];K=(a['count']>=2)&(a['peak']>=1.)
 return crop(P[K],lo=33.2,hi=40.8,zlo=37.81,zhi=52.11,ylim=19.)
T=Path('upper')
qhi=crop(q0,lo=35.25,hi=40.62,zlo=38.75,zhi=50.24,ylim=18.1)
seeds=[np.zeros(7),np.array([.016,.03,0.,.028,-.13,.03,0]),np.array([.009,.018,.003,.12,-.14,.02,-.004]),np.array([.013,.034,.002,.03,-.17,.097,.006])]
def main():
 p,n=sampled()
 t=cKDTree(p);u=cKDTree(upperpoints())
 q=crop(q0,lo=33.,zlo=3.8,zhi=36.9)
 h=crop(q0,lo=35.,zlo=3.9,zhi=36.75,ylim=18.7)
 rng=np.random.default_rng(4177);train=rng.uniform(size=len(h))<.68
 print('length',len(p),len(q),len(h),len(qhi),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**3)
 qtest=h[~train]
 alt('no',0,qtest,t,u,seeds[0],True)
 trials=[]
 for j,(lo,data) in enumerate([(35,h[train]),(33,q[(q[:,0]<35.)]),(33,np.vstack([h[train],q[q[:,0]<35.]])),(36,h[train&(h[:,0]>36.)]),(35,h[train&(np.abs(h[:,1])<15.)])]):
  for l,x in enumerate(seeds):
   a=solve(p,n,data,t,x,iterations=38,mode='hybrid')
   r,e=alt(str(j)+'_'+str(lo),l,qtest,t,u,a,show=(l==1 and j==0))
   trials.append(np.r_[j,l,a,r,e])
 np.save(T/'icp.npy',np.asarray(trials))
if __name__=='__main__':main()
