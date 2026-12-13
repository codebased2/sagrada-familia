"""Validate a source-space to local LiDAR correction without altering the production mesh."""
from align_control import *
from upper_validation import sections
from catalog import writecsv
import time
def lower_data():
 return crop(q0,lo=35.,hi=44.65,zlo=3.9,zhi=36.75,ylim=18.7)
def cvfold(X):
 # Hold out whole 2 m strips in y and z to keep neighbours together.
 ij=np.floor(X[:,1:]/2.).astype(int)
 return (ij[:,0]*11+ij[:,1]*37+116)%5
def stats(t,q,a):
 d=t.query(inv_transform(q,a),distance_upper_bound=5.01)[0]*(1.+a[-1])
 return np.r_[len(d),np.percentile(d,[25,50,75]),np.mean(d<.25),np.mean(d<.5)]
def prepare():
 p,n=sampled(count=925000)
 t=cKDTree(p)
 high=upperpoints();u=cKDTree(high)
 lo=lower_data()
 print('Lower training',len(lo),'high evaluation',len(qhi),'samples',len(p),len(high),flush=True)
 return p,n,t,lo,high,u
def cv():
 p,n,t,lo,h,u=prepare()
 rows=[];trials=[]
 for fold in [-1,0,1,2,3,4]:
  train=lo[cvfold(lo)!=fold];test=lo if fold<0 else lo[cvfold(lo)==fold]
  for k in ([0,1,2] if fold==-1 else [0]):
   a=[np.zeros(7),np.array([.0,.02,.0,.1,-.3,-1.5,.0]),np.array([.0,.02,.0,.1,-.3,-2.5,.0])][k]
   for _ in range(7):
    b=solve(p,n,train,t,a,fscale=.084,iterations=44,mode='hybrid')
    shift=np.linalg.norm(b-a);a=b
    if shift<.0005:break
   trials.append(np.r_[fold,k,a])
   print('fold',fold,k,np.round(a,5),flush=True)
   for band,tree,group in [('all_lower' if fold<0 else 'held_lower',t,test),('upper',u,qhi),('upper38',u,qhi[qhi[:,2]<41.]),('upper41',u,qhi[(qhi[:,2]>=41.)&(qhi[:,2]<44.)]),('upper44',u,qhi[(qhi[:,2]>=44.)&(qhi[:,2]<47.)]),('upper47',u,qhi[qhi[:,2]>=47.])]:
    r0=stats(tree,group,np.zeros(7));r1=stats(tree,group,a)
    record=dict(fold=fold,seed=k,band=band,n=len(group))
    for label,ar in [('original',r0),('transformed',r1)]:
     for head,val in zip(['p25','median','p75','below25cm','below50cm'],ar[1:]):record[label+'_'+head]=round(float(val),5)
    if fold<0 or band in ('upper','held_lower'):print(band,round(r0[2],4),round(r1[2],4),flush=True)
    rows.append(record)
 np.save(T/'validated.npy',np.array(trials))
 writecsv(T/'validated.csv',rows)
 print('RAM',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**3,flush=True)
if __name__=='__main__':cv()
