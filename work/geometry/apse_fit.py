from aligned import *
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
def circle_fit(u,v,seed,prior_radius=None,steps=3):
 parts=np.column_stack((u,v));dist=np.linalg.norm(parts-np.array(seed),axis=1)
 r0=np.quantile(dist,.65)if prior_radius is None else prior_radius
 est=np.array([*seed,r0]);good=np.ones(len(u),bool)
 for i in range(steps):
  def resid(a):
   delta=np.hypot(u[good]-a[0],v[good]-a[1])-a[2]
   return np.r_[delta,(a[:2]-seed)*2]
  q=least_squares(resid,est,loss='soft_l1',f_scale=.25)
  est=q.x;D=np.hypot(u-est[0],v-est[1])
  good=abs(D-est[2])<max(.4,min(1.,np.percentile(abs(D-est[2]),72)))
  if good.sum()<21:break
 return est
def study():
 for center,r0,zz in [((0,22.5),12,(41,133)),((0,0),12,(75,130)),((-11.25,11.25),5,(68,119))]:
  m=usable&(np.hypot(X-center[0],Y-center[1])<r0)
  for lo in range(zz[0],zz[1],5):
   q=m&(H>=lo)&(H<lo+5)
   if q.sum()<30:continue
   p=circle_fit(X[q],Y[q],center)
   d=np.hypot(X[q]-p[0],Y[q]-p[1])
   print(center,lo,q.sum(),np.round(p,2),np.round(np.quantile(d,[.1,.5,.8,.95]),2))
if __name__=='__main__':study()
