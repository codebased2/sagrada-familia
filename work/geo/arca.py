"""Dense upper façade survey. Uses materials distributed as CC BY or CC0, see qa/pedra/delivery.
Reconstruct the sculpture in its own photographic frame above the portal. The load-bearing
backing follows the ICGC datum. The loft between these surveys is in casquet.py."""
import os
from pathlib import Path
import ctypes as C
import numpy as np, cv2,time,sys
root=Path(__file__).resolve().parents[1]
os.chdir(root)
sys.path.insert(0,str(root/'src'))
from lens_gp import project,unproject,calib,crop_region
dst=Path('qa/relief');lib=C.CDLL(str(root/'geo/arca.dylib'))
cv2.setNumThreads(2)
P,I,F=C.c_void_p,C.c_int,C.c_float
class Camera(C.Structure):
    _fields_=[('pixels',P),('w',I),('h',I),('R',F*9),('T',F*3),('f',F),('x0',F),('y0',F),('k1',F),('k2',F)]
lib.find.argtypes=[C.POINTER(Camera),P,I,I,F,F,F,P,F,F,F,I,I,P,I]
lib.find.restype=None
lib.envelope.argtypes=[P,P,I,I,I,P,P]
lib.envelope.restype=None
def addr(x):
    assert x.flags['C_CONTIGUOUS']
    return P(x.ctypes.data)
def raster(primary,faces,w,h):
    primary=np.ascontiguousarray(primary,'f');faces=np.ascontiguousarray(faces,'i')
    depth=np.zeros((h,w),'f');id=np.full((h,w),-1,'i')
    lib.envelope(addr(primary),addr(faces),len(faces),w,h,addr(depth),addr(id))
    return depth,id
class Frustum:
    def __init__(self,ppm=64,main='Sf_gp',limits=(-18.75,18.75,19.25,46.75),base=38.51):
        self.primary=main;self.ppm=ppm;self.base=base;self.C=calib(main)['C'].astype('f')
        self.y0,self.y1,self.z1,self.z0=limits;self.w=int(round((self.y1-self.y0)*ppm));self.h=int(round((self.z0-self.z1)*ppm))
        self.key=('s' if main=='Sf_gp' else str(main)+'s')+str(ppm)
    def coords(self,p):
        k=(self.base-self.C[0])/(p[...,0]-self.C[0])
        Y=self.C[1]+(p[...,1]-self.C[1])*k
        Z=self.C[2]+(p[...,2]-self.C[2])*k
        return np.stack([(Y-self.y0)*self.ppm-.5,(self.z0-Z)*self.ppm-.5,p[...,0]],-1)
    def rays(self,x,rows=None):
        Y=(np.arange(self.w,dtype='f')[None,:]+.5)/self.ppm+self.y0
        Z=self.z0-(np.arange(self.h,dtype='f')[:,None]+.5)/self.ppm
        if rows is not None:Z=Z[rows]
        k=(x-self.C[0])/(self.base-self.C[0])
        return np.stack(np.broadcast_arrays(x,self.C[1]+(Y-self.C[1])*k,self.C[2]+(Z-self.C[2])*k),-1)
    def original(self):
        v=np.load('guests/natal/world.npy');f=np.load('guests/natal/survey.npz')['f']
        depth,order=raster(self.coords(v),f,self.w,self.h)
        return depth,order
    def reference(self,color=False):
        main=self.primary
        area=np.array([[self.base,y,z] for y in (self.y0,self.y1) for z in (self.z0,self.z1)])
        q=project(area,main)
        sc=2 if main=='Sf_gp' and self.ppm<130 else 1
        im,off=crop_region(q.min(0)-48,q.max(0)+48,main,scale=sc,format='rgb')
        scale=calib(main)['K'][0,0]/np.linalg.norm(area.mean(0)-self.C)/sc
        if scale/self.ppm>1.36:im=cv2.GaussianBlur(im,(0,0),scale*.366/self.ppm)
        ref=np.zeros((self.h,self.w,3),'B');valid=np.ones((self.h,self.w),'B')
        for lo in range(0,self.h,186):
            rows=slice(lo,lo+186)
            qq=project(self.rays(self.base,rows),main)
            ref[rows]=cv2.remap(im,np.float32(qq/sc-off),None,cv2.INTER_LINEAR)
            if main=='Sf_gp':
                # Point on the dark canopy is not masonry. Trace the branch silhouette in normalized view.
                w=qq[...,0]/26953.;h=qq[...,1]/30000.
                cut=np.interp(w,[0.,.46,.49,.512,.531,.547,.558,.577,.611,.627,.642,.658,.671,.688,.699,.737,.761,.811,1.],[.811,.819,.819,.797,.791,.755,.748,.727,.718,.7,.678,.678,.696,.70,.716,.739,.756,.798,.787])
                valid[rows]=(h<cut)&(qq[...,0]>9965)&(qq[...,0]<20842)
        if color:return ref,valid
        bgr=ref.astype('f')
        valid[(bgr[...,1]>bgr[...,2]*1.11+6)|(bgr[...,1]>bgr[...,2]*1.39)]=0
        a=np.log(cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)+7.)
        a[cv2.erode(valid,np.ones((9,9),'B'))==0]=-1.
        return np.ascontiguousarray(a)
    def source(self,n):
        c=calib(n)
        img=cv2.imread(str(Path('qa/pedra',str(c['path']))),0)
        f0=c['K'][0,0]
        density=f0/np.linalg.norm(c['C']-np.array([self.base,.0,(self.z0+self.z1)*.5]))
        step=min(1.,self.ppm*1.581/density)
        if step<.979:
            img=cv2.resize(img,None,fx=step,fy=step,interpolation=cv2.INTER_AREA)
        else:step=1.
        pix=cv2.GaussianBlur(np.log(img.astype('f')+7.),(0,0),max(.45,.557*density*step/self.ppm))
        x0,y0=(c['K'][:2,2]+.5)*step-.5
        cam=Camera(addr(pix),pix.shape[1],pix.shape[0],(F*9)(*c['R'].ravel()),(F*3)(*c['t'].ravel()),float(f0)*step,x0,y0,*c['D'][:2])
        return cam,pix
    def solve(self,names,threads=4):
        start=time.perf_counter();ref=self.reference()
        orig,order=self.original()
        print('Lens',self.primary,self.w,self.h,'prior coverage',round((orig>33).mean(),4),'photo',round((ref>0).mean(),4),flush=True)
        self.plot('prior',orig,(orig>0).astype('f'))
        cv2.imwrite(str(dst/(self.key+'-elevation.jpg')),cv2.resize(np.uint8(np.clip((np.exp(ref)-7)*1.761,0,255)),(1125,round(1125*self.h/self.w)),interpolation=cv2.INTER_AREA))
        for n in names:
            p=dst/(self.key+'-'+n+'.npy')
            if p.exists():continue
            tick=time.perf_counter()
            cam,img=self.source(n)
            out=np.zeros((*ref.shape,4),'f')
            # Half-resolution and stereo strips use a whole 20 cm kernel half-radius.
            step=.03375 if self.ppm<=70 else .0225
            count=round((44.-34.)/step)+1
            lib.find(C.byref(cam),addr(ref),self.w,self.h,self.y0,self.z0,self.ppm,addr(self.C),self.base,34.,step,count,round(.156*self.ppm),addr(out),threads)
            mask=(out[...,1]>.591)&(out[...,2]>.13)
            trusted=mask&(orig>36.)
            valid=out[...,0][trusted]-orig[trusted]
            print(n,'%.1fs'%(time.perf_counter()-tick),'pairs',int(mask.sum()),'agree',int(np.count_nonzero(abs(valid)<.18)),'err p10/50/90',np.round(np.percentile(valid,[10,50,90]),3) if len(valid) else '-',flush=True)
            np.save(p,out.astype('f2'))
            del img,cam,out
        print('solver %.1fs'%(time.perf_counter()-start),flush=True)
    def plot(self,name,x,confidence):
        a=np.uint8(np.clip((x-34.)/9,0,1)*255)
        rgb=cv2.applyColorMap(a,cv2.COLORMAP_TURBO).astype('f')*(confidence[...,None].clip(0.,1.))
        cv2.imwrite(str(dst/(self.key+'-'+name+'.jpg')),cv2.resize(rgb.astype('B'),(1125,round(self.h*1125/self.w)),interpolation=cv2.INTER_AREA))
names=['175879185','76779066','69767855','24232361','69767854','69767803','76779194','86475177']
if __name__=='__main__':
    a=Frustum(int(sys.argv[1]) if len(sys.argv)>1 else 64)
    a.solve(names,4)
