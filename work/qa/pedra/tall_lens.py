from viewset import *
from fit_gp import tips
points3=np.vstack([tips,[
 [39.65,-11.32,19.81],[40.5,0,30.12],[40.15,11.05,18.92],
 [37.98,-11.31,6.61],[36.87,0,6.72],[38.02,10.93,6.42],
 [36.3,0.,18.91],[39.57,.18,27.03],[39.42,-7.68,32],[39.35,7.62,32]
 ]])
extra={
 52169149:([(218,47),(299,8),(444,62),(505,150),(285,684),(406,608),(504,706),(279,798),(385,802),(494,809),(390,716),(402,646),(325,568),(465,593)],[99.,-42.,2.,38,1.,3.,1.,30.,.07,.416]),
 72748304:([(215,112),(275,72),(381,39),(436,44),(45,594),(264,422),(485,560),(1,863),(266,861),(536,834),(273,642),(268,477),(179,367),(388,318)],[64,7,2.,38,1,25.,1.,27.])
}
def lens0(n):
 w,h=getimage(n,940).shape[::-1];P,seed=extra[n];p0=params0(n,seed);X=points3;Y=np.array(P)
 s=np.array([28.,24.,3.7,.31,.31,.36,.42,.075,.126,.15,.23])
 def fn(p):
  q=project(X,p,w,h)
  return np.r_[(q[:,:2]-Y).ravel(),(p-p0)/s*3.8]
 p=least_squares(fn,p0,x_scale=s,loss='soft_l1',f_scale=11.,max_nfev=320).x
 print('lens0',n,p, 'err',np.rint(fn(p)[:len(Y)*2].reshape(-1,2)).T,flush=True)
 return p
def refine(n):
 p0=lens0(n);compare(n,p0,940,'control')
 p=p0.copy()
 for size,tol,r in [(1340,.12,.89),(1610,.057,.895),(1810,.021,.893),(2310,.013,.91)]:
  obs=getimage(n,size);h,w=obs.shape;ids,z,b=raster(project(v,p,w,h),w,h);test=sample_atlas(ids,b)
  ties=matches(obs,test,ids,z,b,tol*size,r,nfeat=16500)
  q,e=fit(p,p0,ties,w,h,fscale=2.9 if tol>.05 else 1.6,level=3)
  print('next',n,len(e),np.percentile(e,[30,50,85]),q,flush=True)
  if len(e)<10 or np.median(e)>5.5:break
  p=q
  np.savez(f'upper/{n}-ties.npz',params=p,prior=p0,w=w,h=h,X=ties[0],Y=ties[1],error=e,quality=ties[2])
 compare(n,p,940,'upper')
if __name__=='__main__':
 for n in extra:
  try:refine(n)
  except Exception as e:print(n,e)
