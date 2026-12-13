"""Build greyscale high-frequency residuals on each triangle's existing UV shell.
The script writes only new technical data under delivery. All input JPEGs are read-only.
"""
from projectset import *
import resource,time
dest=ROOT/'delivery'
def mem():
 return f'{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024**3):.2f} GiB peak'
def sigma_lowpass(img,s):
 if s<=3:return cv2.GaussianBlur(img,(0,0),s)
 d=max(2,round(s/2.26))
 h,w=img.shape
 small=cv2.resize(img,(max(12,round(w/d)),max(12,round(h/d))),interpolation=cv2.INTER_AREA)
 a=cv2.GaussianBlur(small,(0,0),s/d)
 return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def field(gray,ppm,atlasPpm=136.):
 # sRGB log residuals preserve fine crevices without inherited broad illumination.
 y=np.log(gray.astype('f')+10.)
 sig=.413*ppm/atlasPpm
 if sig>.44:y=cv2.GaussianBlur(y,(0,0),min(2.8,sig))
 fine=sigma_lowpass(y,ppm*.048)
 medium=sigma_lowpass(y,ppm*.161)
 y-=.61*fine
 del fine
 y-=.39*medium
 del medium
 y*=1.78;np.tanh(y,out=y);y*=.562
 return y
def check_mask(s,gray,ppm):
 # Attenuate where the registered diffuse pattern offers no support.
 # Allow a substantial floor since occlusion and weathering can differ.
 w0,h0=gray.shape[::-1];sc=min(1.,max(.12,44./ppm),3050./max(w0,h0))
 w,h,q,mask0=setup(s,sc=sc)
 idx,z,b=raster(q,w,h)
 ref=sample_atlas(idx,b);del b
 obs=cv2.resize(gray,(w,h),interpolation=cv2.INTER_AREA)
 ok=(idx>=0).astype('f')
 del idx
 bsize=max(9,round(.615*ppm*sc))|1
 blur=lambda a:cv2.boxFilter(a,cv2.CV_32F,(bsize,bsize),normalize=True)
 den=blur(ok)
 valid=np.maximum(den,.06)
 a=np.log(ref.astype('f')+10.)*ok
 g=np.log(obs.astype('f')+10.)*ok
 ex=blur(a)/valid;ey=blur(g)/valid
 ex2=blur(a*a)/valid-ex*ex
 ey2=blur(g*g)/valid-ey*ey
 exy=blur(a*g)/valid-ex*ey
 corr=exy/np.sqrt(np.maximum(ex2,.000169)*np.maximum(ey2,.000169))
 agree=.56+.44*np.clip((corr+.17)/.59,0.,1.)
 # Narrow silhouette protection against foreign objects and missing surfaces.
 edge=cv2.erode(ok,np.ones((3,3),'B'))
 discontinuity=(cv2.dilate(z,np.ones((3,3),'B'))-cv2.erode(z,np.ones((3,3),'B'))>.25)
 agree*=np.where(discontinuity,.60,1.)
 agree*=.31+.69*edge
 agree*=np.clip((obs.astype('f')-1)/12.,.1,1.)*np.clip((254.-obs)/14.,.1,1.)
 agree*=np.clip(.18+den*1.9,.12,1.)
 agree=cv2.GaussianBlur(agree,(0,0),.88)
 return cv2.resize(np.clip(agree*255.,0.,255.).astype('B'),(w0,h0),interpolation=cv2.INTER_LINEAR)
def surface_one(n,S,out,shell,xyz,N):
 t0=time.perf_counter()
 s=spec(n);gray=workimg(s)
 w,h,q,mask0=setup(s,sc=None);assert gray.shape==(h,w)
 cp,L=xyz_cam(s)
 ties=np.load(fitfile(n));d=((ties['X']-s['C'])@s['R'].T)[:,2]
 ppm=float(L[0]/np.median(d));assert 14.<ppm<990.
 mask1=check_mask(s,gray,ppm);cv2.multiply(mask0,mask1,mask0,scale=1./255.)
 del mask1
 hi=field(gray,ppm,136.*S/4096)
 del gray
 inc=incidence(xyz,N,s)
 with np.load(dest/f'cameras/{n}.npz') as a:inc[a['face_visibility']==0]=0
 ids,z,b=raster(q,w,h,needbary=False);del ids
 lib.bake(w,h,len(f),S,ptr(L),ptr(cp),ptr(f),ptr(z),ptr(mask0),ptr(inc),ptr(hi),ptr(uv),ptr(m),ptr(out),ptr(shell))
 print('mapped',n,round(ppm),'px/m',mem(),round(time.perf_counter()-t0,2),'s',flush=True)
def finish_tile(j,t,sh,S,folder):
 # Encode 128 as neutral, feather poor support to neutral and dilate island colours
 # only into unoccupied texels. The original UV shells and UV channel are retained.
 counts=np.bincount(sh.ravel());valid=sh>0
 hi=t[:,:,0]/np.maximum(1.e-9,t[:,:,1])
 q=t[:,:,2]
 c=np.clip(np.sqrt(q/.39),0.,1.)
 c*=np.clip(.45+q*5.,0.,1.)
 hi*=c
 encoded=np.clip(np.rint(128.+242.*hi),18.,238.).astype('B')
 confidence=np.rint(255.*c).astype('B')
 empty=(sh==0).astype('B')
 dist,lab=cv2.distanceTransformWithLabels(empty,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
 idx=np.flatnonzero(valid)
 # distance-transform labels for feature pixels need not be row-major on all builds
 lut=np.zeros((int(lab.max()+1),),'B');lut[lab.ravel()[idx]]=encoded.ravel()[idx]
 ext=lut[lab]
 factor=np.clip(2.-dist/max(2.,.00155*S),0.,1.)
 wall=np.rint((ext.astype('f')-128.)*factor+128.).astype('B')
 wall[valid]=encoded[valid]
 assert np.isfinite(t).all()
 assert cv2.imwrite(str(folder/f'detail{j:02}.png'),wall,[cv2.IMWRITE_PNG_COMPRESSION,4])
 assert cv2.imwrite(str(folder/f'support{j:02}.png'),cv2.resize(confidence,(1024,1024),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_PNG_COMPRESSION,4])
 return dict(tile=j,pixels=int(counts[1]),supported=int(np.sum(confidence>32)),strong=int(np.sum(confidence>170)),std=float(encoded[valid].std()),mean=float(encoded[valid].mean()))
def bake(S=4096,folder=dest/'detail'):
 folder.mkdir(exist_ok=True)
 xyz,N,area=geom()
 out=np.zeros((8,S,S,3),'f')
 shell=np.zeros((8,S,S),'B')
 for ix,n in enumerate(direct):surface_one(n,S,out,shell if ix==0 else None,xyz,N)
 stats=[]
 for j in range(8):
  st=finish_tile(j,out[j],shell[j],S,folder);stats.append(st);print('tile',st,mem(),flush=True)
 (folder/'support.json').write_text(json.dumps(stats,indent=2))
if __name__=='__main__':bake()
