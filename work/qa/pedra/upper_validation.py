from dense import *
def gpcheck(P):
 s=spec(GPUSED);W,H,q,mask0=setup(s,sc=.63,limit=5200)
 ids,z,b=raster(q,W,H,needbary=False)
 o,s0,w,h=worksize(s)
 pp=project(P,s['params'],s['w'],s['h']);xy=np.rint(((pp[:,:2]+.5)*s0-o)*.63-.5).astype('i')
 inside=(xy[:,0]>=0)&(xy[:,0]<W)&(xy[:,1]>=0)&(xy[:,1]<H)
 diff=np.full(len(P),np.nan,'f')
 diff[inside]=pp[inside,2]-z[xy[inside,1],xy[inside,0]]
 diff[abs(diff)>100]=np.nan
 return diff
def sections(P):
 x,y,z=P.T
 D=[d for d in csv.DictReader(open('../../geometry/survey/bell_tower_sections.csv')) if d['facade']=='Nativity']
 err=[];which=[];rad=[]
 for tower in ('Barnabas','Simon','Jude','Matthias'):
  a=np.array([[float(d[k]) for k in ('z_m','cx_m','cy_m','x_radius_m','y_radius_m')] for d in D if d['tower']==tower])
  u,cx,cy,rx,ry=a.T
  cx,cy,rx,ry=[np.interp(z,u,v) for v in (cx,cy,rx,ry)]
  dy=(y-cy)/ry;dx=(x-cx)/rx
  r=np.sqrt(dy**2+dx**2)
  err.append((r-1.)*np.sqrt(rx*ry))
  which.append(abs(dy));rad.append(r)
 i=np.argmin(which,axis=0)
 return i,np.take_along_axis(np.array(err),i[None],0)[0],np.min(which,axis=0)
def summary(ppm):
 a=np.load(T/f'consensus{ppm}.npz');P=a['P'];c=a['count'];p=a['peak']
 x,y,z=P.T
 diff=gpcheck(P)
 idx,err,frac=sections(P)
 print('n',len(P))
 for sel in [p>0,p>1.,p>1.3,c>=3,c>=4]:
  ok=sel & (z<37.5)&np.isfinite(diff)
  print('available',sel.sum(),'z38–50',np.sum(sel&(z>=38.)&(z<50.)),'raw depth',ok.sum(),'abs',np.round(np.percentile(abs(diff[ok]),[25,50,75,90]),3),'signed',np.round(np.median(diff[ok]),3),'Bad.25m',round(np.mean(abs(diff[ok])>.25),3))
 for i0 in range(4):
  for l,u in [(38,42),(42,46),(46,50),(50,54)]:
   k=(idx==i0)&(frac<.72)&(z>l)&(z<u)&(x>34.5)&(p>1.)
   if k.any():print(i0,l,u,k.sum(),'rad',np.percentile(err[k],[10,25,50,75,90]).round(2))
if __name__=='__main__':summary(int(sys.argv[1]) if len(sys.argv)>1 else 26)
