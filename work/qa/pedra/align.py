"""Calibrate original photographs directly on the registered survey by 2D/3D ties."""
from rendercpu import *
np.set_printoptions(suppress=True,precision=4)
seeds={
 76779066:[85,-1.5,2.1,38,.5,33,2,28.8],
 175879185:[55.,.8,3.5,38,.2,25.5,.4,27.6],
 151714573:[87.,-12.,2.,38,.1,34.4,3,60],
 69767855:[56,-1.8,3.,38,-1.1,28,-2,27],
 69767770:[47.,11.2,3.,38.,11.3,10.4,0,27],
 69767852:[46.8,-11.3,3.,38.,-11.3,10.1,0,27],
 175879200:[39.,-.25,3.18,37.,0.,9.3,0,34],
 69767803:[60,0.,3.,38.,0.,26.,0,27],
 69767796:[48.,-10.9,3.,38.,-11.35,11.8,0,27],
 76779194:[57,.1,3.,38.,0.,22.8,0,28.8],
 76779271:[52,.5,3.,38.,.1,17.3,0,28.8],
 69767854:[58.,0.,3.,38.,0.,37.,0,27],
 121206360:[66,-.5,1.8,38.,0.,23.,0,24],
 121206325:[52,0.,2.,38.,0.,19.,0,24],
}
def params0(n,seed=None):
 a=seed or seeds[n];return np.r_[ray(*a[:7]),lens(*a[7:])]
def enhance(img):
 a=img.astype(np.float32)
 m=lowpass(a,8)
 d=a-m
 s=np.sqrt(lowpass(d*d,7)+25)
 out=np.clip(125+40*d/s,0,255).astype('B')
 return out
def features(im,mask=None,limit=12500):
 sf=cv2.SIFT_create(limit,3,.018,11,1.6)
 k,d=sf.detectAndCompute(enhance(im),mask)
 xy=np.array([x.pt for x in k])
 d=np.sqrt(d/np.maximum(d.sum(1,keepdims=True),.0001))
 return xy,d
def matches(photo,render,ids,z,bary,lim,ratio=.88,nfeat=11000,desc=None):
 cv2.setRNGSeed(2424)
 mask=cv2.erode((ids>=0).astype('B')*255,np.ones((7,7),'B'))
 px,d1=desc if desc is not None else features(photo,None,nfeat)
 rx,d2=features(render,mask,nfeat)
 fm=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=70))
 first=fm.knnMatch(d2,d1,k=2)
 rr=np.array([a.queryIdx for a,b in first if a.distance < ratio*b.distance])
 pp=np.array([a.trainIdx for a,b in first if a.distance < ratio*b.distance])
 qual=np.array([a.distance/b.distance for a,b in first if a.distance < ratio*b.distance])
 if not len(rr):raise ValueError('no matches')
 p=px[pp];r=rx[rr];e=np.linalg.norm(p-r,axis=1)
 sel=(e<lim)
 if sel.sum()<8:raise ValueError('few matches '+str(sel.sum()))
 p=p[sel];r=r[sel];qual=qual[sel];e=e[sel]
 if len(p)>18 and lim>8:
  aff,mask2=cv2.estimateAffinePartial2D(r,p,method=cv2.RANSAC,ransacReprojThreshold=max(4,lim*.17),maxIters=6500,confidence=.999)
  if mask2 is not None and mask2.sum()>10:
   sel=mask2.flatten()>0;p=p[sel];r=r[sel];e=e[sel];qual=qual[sel]
 ri=np.rint(r).astype('i');x=ri[:,0];y=ri[:,1]
 world=points(ids[y,x],bary[y,x]).astype(float)
 p+=ri-r
 return world,p,qual,e
def fit(start,prior,ties,width,height,fscale=2.,level=1):
 X,Y,quality,d0=ties
 if level==0:q=np.array([4.,4.,.8,.07,.07,.07,.022,.004,.004,.006,.001])
 if level==1:q=np.array([5.,5.,1.,.08,.08,.08,.036,.007,.007,.032,.014])
 if level==2:q=np.array([8.,8.,1.25,.12,.12,.12,.05,.014,.014,.073,.083])
 if level==3:q=np.array([9.,9.,1.3,.12,.12,.12,.09,.033,.033,.084,.116])
 def fn(u):
  p=project(X,u,width,height)[:,:2]
  err=(p-Y)*np.clip(1.38-quality*.61,.56,1.25)[:,None]
  return np.r_[err.ravel(),(u-prior)/q*(min(4.,fscale)*max(1.,np.sqrt(len(X)/170.)))]
 opt=least_squares(fn,start,loss='soft_l1',f_scale=fscale,max_nfev=55,x_scale=q)
 err=np.linalg.norm(project(X,opt.x,width,height)[:,:2]-Y,axis=1)
 return opt.x,err
def run(n,seed=None,first=None,levels=None,out='calibration'):
 p0=params0(n,seed);p=p0.copy() if first is None else first
 if levels is None:levels=[(1200,.21,.855,0),(1440,.09,.87,1),(1770,.036,.9,2),(2150,.018,.907,3)]
 print('start',n,p.round(4))
 for i,(lim,tol,ratio,lv) in enumerate(levels):
  obs=getimage(n,lim);h,w=obs.shape
  idx,z,bary=raster(project(v,p,w,h),w,h)
  pred=sample_atlas(idx,bary)
  ties=matches(obs,pred,idx,z,bary,tol*lim,ratio=ratio,nfeat=min(18000,int(lim*6.8)))
  q,e=fit(p,p0,ties,w,h,fscale=max(1.35,tol*lim*.036),level=lv)
  print(i,'matches',len(e),'med',np.round(np.median(ties[3]),1),'->',np.percentile(e,[25,50,75,90]).round(2),'V',q.round(4),flush=True)
  if np.sum(e<lim*.009)<6:print('Poor fit');break
  p=q
  np.savez(f'{out}/{n}-ties.npz',params=p,prior=p0,w=w,h=h,X=ties[0],Y=ties[1],error=e,quality=ties[2])
 compare(n,p,960,'align')
 return p
if __name__=='__main__':
 for j in sys.argv[1:]:
  try:run(int(j))
  except Exception as e:print(j,repr(e),flush=True)
