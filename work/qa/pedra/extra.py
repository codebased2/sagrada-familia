from viewset import *
def xcal(n,ref,srcSIZE=1270,outSIZE=1300,crop=None,ratio=.82,threshold=15.,seed=None):
 i=getimage(n,outSIZE);h,w=i.shape
 a=np.load(f'calibration/{ref}-ties.npz');p=a['params']
 original=getimage(ref,srcSIZE);H,W=original.shape
 q=project(v,p,W,H)
 if crop is not None:
  crop=np.rint(np.array(crop)*[W,H,W,H]).astype('i')
  q[:,:2]-=crop[None,:2]
  original=original[crop[1]:crop[3],crop[0]:crop[2]];H,W=original.shape
 ids,z,bary=raster(q,W,H)
 cv2.setRNGSeed(2437)
 feat,d1=features(i,None,12800)
 feat2,d2=features(original,(ids>=0).astype('B')*255,16900)
 fm=cv2.FlannBasedMatcher(dict(algorithm=1,trees=6),dict(checks=94))
 matches0=fm.knnMatch(d2,d1,k=2)
 ok=[(a.queryIdx,a.trainIdx,a.distance/b.distance) for a,b in matches0 if a.distance<ratio*b.distance]
 ar=np.array(ok);xy=feat2[ar[:,0].astype(int)];ob=feat[ar[:,1].astype(int)]
 H,m=cv2.findHomography(xy,ob,cv2.USAC_MAGSAC,threshold,maxIters=18800,confidence=.999)
 if H is None or m.sum()<8:raise ValueError(('few',m.sum()))
 sel=m.ravel()>0;xy=xy[sel];ob=ob[sel];ar=ar[sel]
 r=np.rint(xy).astype('i');x,y=r.T
 X=points(ids[y,x],bary[y,x]).astype(float)
 Y=ob.copy();quality=ar[:,2]
 # Map pic estimate centre to world
 anchor=np.array([[w*.5,h*.5],[w*.25,h*.5],[w*.75,h*.5]],float)
 rv=cv2.perspectiveTransform(anchor.reshape(-1,1,2),np.linalg.inv(H))[:,0,:]
 dy=rv[2]-rv[1]
 sx=w*.5/np.linalg.norm(dy)
 roll=-np.rad2deg(np.arctan2(dy[1],dy[0]))
 if seed is None:
  fitseed=ray(*p[:3],*np.median(X[np.argsort(np.linalg.norm(Y-anchor[0],axis=1))[:min(20,len(Y))]],0),roll)
  p0=np.r_[fitseed,p[6]*srcSIZE*sx/outSIZE,0.,0.,0.,0.]
 else:p0=params0(n,seed)
 print('seed',n,'N',len(X),p0,flush=True)
 start=p0.copy()
 for i,l in enumerate([1,2,3]):
  u,err=fit(start,p0,(X,Y,quality,None),w,h,[12,5,1.8][i],l)
  start=u
  print('xcal',n,ref,np.percentile(err,[25,50,80,90]),u,flush=True)
  mask=(err<[31.,14.,7.][i]);X=X[mask];Y=Y[mask];quality=quality[mask]
 if len(X)>8:
  compare(n,start,900,'xfit')
  try:
   return run(n,[*start[:3],*np.median(X,axis=0),0.,start[6]*36],start,levels=[(1200,.045,.895,1),(1660,.038,.91,2),(2160,.022,.915,3)])
  except Exception as e:
   print(e);err=np.linalg.norm(project(X,start,w,h)[:,:2]-Y,axis=1)
   np.savez(f'calibration/{n}-from{ref}.npz',params=start,X=X,Y=Y,error=err,w=w,h=h)
   return start
def main():
 attempts=[
 (69767796,69767770,1690,1370,None,.81,14.,[46,10.95,3.35,38.4,11.35,11.05,0,27]),
 (69767856,69767855,5950,950,[.43,.445,.64,.76],.835,12.,[56.7,-.52,3.66,38.4,.0,27.37,1,177.]),
 (69767849,69767852,2750,1220,[0.,.24,.64,1.],.795,18.,[43.7,-10.56,3.4,38.9,-13.,8.2,0,67]),
 (69767846,69767852,2850,1140,[.51,.03,.997,.91],.87,18.,[43.7,-10.56,3.4,39.,-8.65,9.2,1,57]),
 (121206360,76779066,2000,1520,None,.87,19.,[68.,-.2,2.55,38.,0.,23.6,0,18.6]),
 (52169149,76779066,1890,1360,None,.85,22.,[104.,-18.7,1.26,38.,.1,39.6,0,34]),
 ]
 for a in attempts:
  try:xcal(*a)
  except Exception as e:print(str(e),flush=True)
if __name__=='__main__':main()
