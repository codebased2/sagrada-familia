from projectset import *
from scipy.spatial import cKDTree
from collections import defaultdict
from functools import lru_cache
ns=['Sf_gp','175879185','76779066','69767855','69767854','69767803','24232361','76779194','86475177']
T=Path('upper')
TEMP=Path('tmp')
def getupper(n):
 s=spec(n)
 if n==GPUSED:
  o=np.array([1552,2240]);sc=.25;w=4072;h=3370
  path=TEMP/'gp-upper.pgm'
  if not path.exists():subprocess.run(['djpeg','-crop',f'{w}x{h}+{o[0]}+{o[1]}','-grayscale','-scale','1/4','-outfile',str(path),str(source(n))],check=True)
  image=cv2.imread(str(path),0);assert image.shape==(h,w)
  return image,o,sc
 return workimg(s),np.array([0.,0.]),1.
def project_grid(s,X,ys,zs,o,sc):
 C,R,K=s['C'].astype('f'),s['R'].astype('f'),s['K'].astype('f');d=s['D']
 x,y,z=(row[0]*(X-C[0])+row[1]*(ys-C[1])+row[2]*(zs-C[2]) for row in R)
 x/=z;y/=z;t=x*x+y*y
 k=(1.+t*(np.float32(d[0])+np.float32(d[1])*t))*K[0,0]*sc
 return (x*k+(K[0,2]+.5)*sc-o[0]-.5).astype('f'),(y*k+(K[1,2]+.5)*sc-o[1]-.5).astype('f')
def rays(s,p):
 xy=(p-s['K'][:2,2])/s['K'][0,0];txy=xy.copy()
 k1,k2=s['D'][:2]
 for _ in range(10):
  rr=(txy*txy).sum(1,keepdims=True);txy=xy/(1.+rr*(k1+rr*k2))
 ray=np.column_stack((txy,np.ones(len(p))))@s['R']
 return ray/np.linalg.norm(ray,axis=1,keepdims=True)
def extract(n,ppm=51.,x=37.5,zlo=25.,zhi=58.):
 nm=TEMP/f'upper{int(ppm)}-{n}.npz'
 if nm.exists():return np.load(nm)
 W=round(ppm*40.);H=round(ppm*(zhi-zlo))
 Y=(np.arange(W,dtype='f')[None,:]+.5)/ppm-20.;Z=zhi-(np.arange(H,dtype='f')[:,None]+.5)/ppm
 s=spec(n);photo,offset,sc=getupper(n)
 xp,yp=project_grid(s,x,Y,Z,offset,sc)
 warp=cv2.remap(photo,xp,yp,cv2.INTER_LINEAR)
 del xp,yp,photo
 m=cv2.erode((warp>8).astype('B')*255,np.ones((17,17),'B'))
 kp,d=features(warp,m,limit=26000)
 X=np.column_stack((np.full(len(kp),x),(kp[:,0]+.5)/ppm-20.,zhi-(kp[:,1]+.5)/ppm))
 pixels=project(X,s['params'],s['w'],s['h'])[:,:2]
 ray=rays(s,pixels)
 np.savez(nm,k=kp,d=d,x=X,p=pixels,v=ray)
 print(n,len(kp),flush=True)
 return np.load(nm)
def dots(x,y):return (x*y).sum(1)
def balance(A,B,aa,bb):
 d=B-A;x=dots(aa,bb);a=aa@d;b=bb@d
 t=(a-b*x)/(1-x*x)
 ta=A+aa*t[:,None]
 tb=B+bb*(t*x-b)[:,None]
 return (ta+tb)*.5,np.linalg.norm(ta-tb,axis=1)
def pair(a,b,ppm,ratio=.844):
 name=T/f'pair{int(ppm)}-{a}-{b}.npz'
 if name.exists():return np.load(name)
 sa=spec(a);sb=spec(b)
 aa=extract(a,ppm);bb=extract(b,ppm)
 cv2.setRNGSeed(1337)
 fm=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=90))
 fwd=fm.knnMatch(aa['d'],bb['d'],k=2)
 selected=[(m.queryIdx,m.trainIdx,m.distance/s.distance) for m,s in fwd if s.distance>0 and m.distance<s.distance*ratio]
 ar=np.array(selected);ai=ar[:,0].astype('i');bi=ar[:,1].astype('i')
 a0=aa['v'][ai];b0=bb['v'][bi]
 xyz,dist=balance(sa['C'],sb['C'],a0,b0)
 mask=(xyz[:,0]>32.5)&(xyz[:,0]<42.25)&(np.abs(xyz[:,1])<19.9)&(xyz[:,2]>24.)&(xyz[:,2]<58.5)
 valid=mask&(dist<.12)
 ang=np.arccos(np.clip(dots(a0,b0),-1.,1.))*180/np.pi
 p50,p90=np.percentile(dist[mask],[50,90]) if mask.any() else [-1,-1]
 print(a,b,'initial',len(ar),'extent',mask.sum(),'gap',round(p50,3),round(p90,3),'within 12cm',valid.sum(),'angle',round(np.median(ang[valid]),2) if valid.any() else None,flush=True)
 np.savez(name,ai=ai[mask],bi=bi[mask],score=ar[mask,2],xyz=xyz[mask],gap=dist[mask],angle=ang[mask])
 return np.load(name)
def collate(ppm):
 groups=defaultdict(list)
 a=ns[0];aa=extract(a,ppm)
 for j,b in enumerate(ns[1:],1):
  k=pair(a,b,ppm,ratio=.856)
  for i in np.flatnonzero((k['gap']<.109)&(k['angle']>12)):
   groups[k['ai'][i]].append((j,k['bi'][i],k['xyz'][i],k['gap'][i],k['score'][i]))
 pts=[];refs=[];sigmas=[]
 for index,obs in groups.items():
  if len(obs)<2:continue
  xyz=np.array([r[2] for r in obs]);det=np.linalg.norm(xyz[:,None]-xyz[None,:],axis=2)<.126
  sel=np.flatnonzero(det[np.argmax(det.sum(1))])
  if len(sel)<2:continue
  c=xyz[sel].mean(axis=0);std=np.linalg.norm(xyz[sel]-c,axis=1).mean()
  refs.append([(0,int(index))]+[(int(obs[j][0]),int(obs[j][1])) for j in sel]);pts.append(c);sigmas.append(std)
 print('Tracks',len(pts),'hist',np.histogram(np.array(pts)[:,2],bins=[24,30,35,38,42,46,50,55,60])[0],flush=True)
 (T/f'tracks{int(ppm)}.json').write_text(json.dumps(refs))
 np.savez(T/f'points{int(ppm)}.npz',xyz=np.array(pts),sigmas=np.array(sigmas),count=np.array([len(r) for r in refs]))
if __name__=='__main__':collate(float(sys.argv[1]) if len(sys.argv)>1 else 51.)
