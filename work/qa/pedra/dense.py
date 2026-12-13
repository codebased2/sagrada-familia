from upper_ties import *
import time,resource
base=37.5
inputs=['76779066','175879185','24232361','69767855','69767854']
def gs(s,ppm):
 im,off,sc=getupper(s['n'])
 img=np.log(im.astype('f')+8.)
 del im
 # Isotropic antialiasing for comparisons. Approximate local samples at the middle band.
 p=project(np.array([[base,0.,41.],[base,1.,41.],[base,0.,42.]]),s['params'],s['w'],s['h'])[:,:2]
 density=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[0]))*.5*sc
 smooth=np.clip(.46*density/ppm,.41,3.5)
 img=cv2.GaussianBlur(img,(0,0),float(smooth))
 return img,off,sc
def target(ppm):
 W,H=round(40*ppm),round(23*ppm)
 y=(np.arange(W,dtype='f')[None,:]+.5)/ppm-20
 z=54.-(np.arange(H,dtype='f')[:,None]+.5)/ppm
 return y,z
def remap(n,s,x,Y,Z,image,o,sc):
 u,v=project_grid(s,x,Y,Z,o,sc)
 return cv2.remap(image,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def box(x,size):
 return cv2.boxFilter(x,cv2.CV_32F,(size,size),normalize=True)
def stats(ref,size):
 mean=box(ref,size);rms=1./np.sqrt(np.maximum(0.,box(ref*ref,size)-mean*mean)+.00066)
 return mean,rms
def corr(obs,ref,m0,ir0,size):
 mean=box(obs,size)
 var=np.maximum(0.,box(obs*obs,size)-mean*mean)
 ncc=(box(obs*ref,size)-mean*m0)*ir0
 return ncc/np.sqrt(var+.00066)
def run(ppm,ns=inputs):
 tg=time.perf_counter();Y,Z=target(ppm);gp=spec(GPUSED);C=gp['C'].astype('f')
 sh=slice(None)
 src=gs(gp,ppm);ref=remap(GPUSED,gp,base,Y,Z,*src);del src
 size=round(.368*ppm)|1
 size1=max(5,round(size*.53)|1)
 stat=stats(ref,size);stat1=stats(ref,size1)
 planes=np.arange(32.,41.251,.042,dtype='f')
 for n in ns:
  name=Path(f'upper/dense{ppm}-{n}.npz')
  if name.exists():continue
  print('analysing',n,flush=True)
  t=time.perf_counter();s=spec(n);src=gs(s,ppm)
  result=np.empty((len(planes),*ref.shape),'B')
  for j,x in enumerate(planes):
   k=(x-C[0])/(base-C[0]);y=(Y-C[1])*k+C[1];z=(Z-C[2])*k+C[2]
   a=remap(n,s,x,y,z,*src)
   score=.67*corr(a,ref,*stat,size)+.33*corr(a,ref,*stat1,size1)
   result[j]=np.clip((score+.25)*203.+.5,0.,255.).astype('B')
  del src
  bestindex=np.argmax(result,axis=0).astype('i')
  k0=np.take_along_axis(result,bestindex[None,...],axis=0)[0].astype('f')
  kL=np.take_along_axis(result,np.maximum(0,bestindex-1)[None,...],axis=0)[0].astype('f')
  kR=np.take_along_axis(result,np.minimum(len(result)-1,bestindex+1)[None,...],axis=0)[0].astype('f')
  dx=np.clip((kR-kL)/np.maximum(.001,2.*(k0*2.-kL-kR)),-.5,.5)
  x=planes[bestindex]+dx*.042
  for j in range(len(result)):
   result[j][abs(bestindex-j)<=10]=0
  second=result.max(0)
  peak=k0/203.-.25;diff=(k0-second)/203.
  peak[(bestindex<2)|(bestindex>len(planes)-3)]=0
  np.savez_compressed(name,x=x,peak=peak,diff=diff)
  print(n,'time',round(time.perf_counter()-t,1),'peak',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**3,2),'GiB','strong',round(np.mean((peak>.6)&(diff>.12)),3),flush=True)
  del result
 print('all',time.perf_counter()-tg,flush=True)
def points_at(x,ppm):
 Y,Z=target(ppm);C=spec(GPUSED)['C'].astype('f')
 k=(x-C[0])/(base-C[0])
 return np.stack([x,(Y-C[1])*k+C[1],(Z-C[2])*k+C[2]],axis=2)
def compare_all(p,label=''):
 qtop=p[(p[:,2]>=38.2)&(p[:,2]<50.)];qlow=p[p[:,2]<37.6]
 # Lower zone checked against nearest raw vertex. Reference triangulation spacing is ~8 cm.
 print(label,len(p),'low',len(qlow),'top',len(qtop),flush=True)
 if len(qlow):
  d=cKDTree(v).query(qlow)[0]
  print('NN low',np.round(np.percentile(d,[25,50,75,90]),3),flush=True)
 if len(qtop):
  high=np.load('../../guests/survey.npy')
  k=(high[:,0]>32.)&(high[:,0]<42.)&(abs(high[:,1])<19.6)&(high[:,2]>=38.2)&(high[:,2]<50.)
  obs=high[k]
  d=cKDTree(obs).query(qtop)[0]
  d2=cKDTree(qtop).query(obs)[0]
  print('NN high',np.round(np.percentile(d,[25,50,75,90]),3),'nearest from LiDAR',np.round(np.percentile(d2,[15,25,50,75]),3),flush=True)
def quick(ppm):
 D=[np.load(T/f'dense{ppm}-{n}.npz') for n in inputs if (T/f'dense{ppm}-{n}.npz').exists()]
 if len(D)<2:return
 x=np.stack([a['x'] for a in D]);p=np.stack([a['peak'] for a in D]);diff=np.stack([a['diff'] for a in D])
 conf=np.clip((p-.365)/.425,0.,1.)*np.clip((diff-.01)/.18,0.,1.)
 # Find a coherent mode across independent baselines with spatially local agreement.
 weight=np.zeros_like(conf);cnt=np.zeros_like(p,dtype='i')
 for j,v0 in enumerate(x):
  for i,v1 in enumerate(x):
   r=np.clip(1.-np.abs(v0-v1)/.187,0.,1.)
   weight[j]+=r*conf[i]
   cnt[j]+=((r>.13)&(conf[i]>.15))
 i=np.argmax(weight,axis=0)
 take=lambda a:np.take_along_axis(a,i[None,...],axis=0)[0]
 peak=take(weight);X=take(x);N=take(cnt)
 rr=np.clip(1.-np.abs(X-x)/.187,0.,1.)*conf
 X=np.sum(x*rr,axis=0)/np.maximum(.001,np.sum(rr,axis=0))
 P=points_at(X,ppm)
 ok=(N>=2)&(peak>.82)&(X>33.)&(X<41.)
 ok&=(cv2.boxFilter(ok.astype('f'),-1,(5,5))>.33)
 compare_all(P[ok],'consensus')
 np.savez_compressed(T/f'consensus{ppm}.npz',P=P[ok],peak=peak[ok],count=N[ok],mask=ok)
 shade=cv2.applyColorMap(np.clip((X-34.)*36.,0.,255.).astype('B'),cv2.COLORMAP_TURBO)
 shade[~ok]=17;cv2.imwrite(str(T/f'depth{ppm}.png'),shade)
if __name__=='__main__':
 ppm=int(sys.argv[1]) if len(sys.argv)>1 else 26
 run(ppm)
 quick(ppm)
