"""Lens registration against the textured mesh. See geo/vitri.cpp.
Angles are degrees, in the order bearing from +y, tilt and roll."""
from pathlib import Path
import os,sys,ctypes as ct,cv2,numpy as np,json
from scipy.optimize import least_squares
from functools import lru_cache
os.chdir(Path(__file__).resolve().parent.parent)
root=Path('guests/interiors')
q=Path('qa/vitri');q.mkdir(parents=True,exist_ok=True)
db=np.load(root/'survey.npz')
xyz=np.ascontiguousarray(np.load(root/'world.npy'),'f')
f=np.ascontiguousarray(db['f'],'i')
uv=np.ascontiguousarray(db['uv'],'f');m=np.ascontiguousarray(db['m'],'i')
dll=ct.CDLL(str(Path('geo/vitri.dylib').resolve()))
P=ct.c_void_p;I=ct.c_int
dll.draw.argtypes=[P,P,P,P,I,P,I,I,I,P,P,P,P,P];dll.draw.restype=None
def addr(x):
    if x is None:return None
    assert x.flags.c_contiguous
    return P(x.ctypes.data)
cv2.setNumThreads(2)
@lru_cache(1)
def textures():return np.stack([cv2.imread(str(root/s)) for s in db['images']],0)
def view_pose(params):
    center=params[:3]
    yaw,pitch,roll=np.radians(params[3:6])
    c,s=np.cos(yaw),np.sin(yaw)
    d=np.array([s*np.cos(pitch),c*np.cos(pitch),np.sin(pitch)])
    u=np.array([c,-s,0]);v=np.cross(d,u)
    t=np.cos(roll);r=np.sin(roll)
    return np.array([u*t+v*r,-u*r+v*t,d]),center
def project(params,wh,v=xyz):
    r,c=view_pose(params)
    w,h=wh
    p=(v-c)@r.T;xy=p[:,:2]/np.maximum(.01,p[:,2:3])
    sq=np.minimum((.701/max(.251,params[6]))**2,(xy*xy).sum(1))
    k1,k2=params[7:9]
    xy=xy*(np.clip(1.+sq*(k1+k2*sq),.817,1.291)*(max(w,h)*params[6]))[:,None]
    if len(params)>9:xy+=np.array(params[9:11])*max(w,h)
    xy+=[.5*w-.5,.5*h-.5]
    return np.column_stack((xy,p[:,2])).astype('f' if len(v)>10000 else 'd')
def render(params,wh,texture=True,here=True,v=xyz):
    w,h=wh
    projected=np.ascontiguousarray(project(params,wh,v),'f')
    dist=np.full((h,w),1.e4,'f');index=np.full((h,w),-1,'i')
    image=np.zeros((h,w,3),'uint8') if texture else None
    space=np.zeros((h,w,3),'f') if here else None
    t=textures()
    dll.draw(addr(projected),addr(uv),addr(f),addr(m),len(f),addr(t),t.shape[1],w,h,addr(dist),addr(index),addr(image),addr(space),addr(v))
    return image,dist,index,space
def photo(name,length=1300):
    fn=Path('photography/raw')/(str(name)+'.jpg')
    from PIL import Image
    with Image.open(fn) as p:
        ratio=p.width/p.height
        w,h=(length,round(length/ratio)) if ratio>=1 else (round(length*ratio),length)
    im=cv2.imread(str(fn),cv2.IMREAD_REDUCED_COLOR_2 if length<=2500 else cv2.IMREAD_COLOR)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
def grey(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype('f')
    low=cv2.GaussianBlur(g,(0,0),max(2.1,max(g.shape)/121.))
    high=(g-low)/np.maximum(17.,low)
    return np.clip(123+high*191,0,255).astype('uint8')
def rootsift(im):
    feat=cv2.SIFT_create(nfeatures=21004,contrastThreshold=.018,edgeThreshold=13,sigma=1.35)
    kp,d=feat.detectAndCompute(grey(im),None)
    if d is None:return np.zeros((0,2),'f'),np.zeros((0,128),'f')
    d=np.sqrt(d/np.maximum(1.e-6,d.sum(1)[:,None]))
    return np.array([k.pt for k in kp],'f'),d
def match(p1,d1,p2,d2,maxdist=200,ratio=.862):
    if not len(p1) or not len(p2):return np.empty((0,2),'i')
    matcher=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=98))
    pairs=matcher.knnMatch(d1,d2,k=2)
    a=np.array([(x.queryIdx,x.trainIdx) for x,y in pairs if x.distance<ratio*y.distance],'i').reshape(-1,2)
    return a[np.linalg.norm(p1[a[:,0]]-p2[a[:,1]],axis=1)<maxdist]
def refine(params,wh,v,p,scale=8.,mode=0):
    base=np.array(params,dtype='d')
    whmax=max(wh);scale_corr=whmax/1400.
    den=np.array([1.4,6.115,.21,4.,15.,6.,.112,.087,.031,.023,.023])[:len(base)]*1.35
    if mode==1:den=np.array([2.,3.,.254,1.764,3.,1.764,.109,.136,.066,.023,.023])[:len(base)]
    def err(x):
        a=base+x*den
        delta=project(a,wh,v)[:,:2]-p
        return np.r_[delta.ravel(),x*scale_corr*6.]
    cur=np.zeros_like(base)
    for sigma in [scale,scale*.427,scale*.234]:
        bounds=(np.array([-1.789,-2.718,-1.115,-3.,-2.131,-3.8,-1.263,-1.423,-1.756,-1.371,-1.571]),np.array([1.789,2.718,1.115,3.,2.131,3.8,1.263,1.423,1.756,1.371,1.571]))
        out=least_squares(err,cur,bounds=bounds,loss='cauchy',f_scale=sigma*scale_corr,max_nfev=100)
        cur=out.x
    result=base+cur*den
    res=np.linalg.norm(project(result,wh,v)[:,:2]-p,axis=1)
    return result,res
def check(name,params,n=960,stem='start',show=True,feat=False):
    photo0=photo(name,n)
    h,w=photo0.shape[:2];wh=(w,h)
    im,depth,ix,space=render(params,wh)
    if show:cv2.imwrite(str(q/(str(name)+'-'+stem+'.jpg')),np.hstack([photo0,im]))
    if feat:
        kp,d=rootsift(photo0)
        sp,sd=rootsift(im)
        return im,space,kp,d,sp,sd
def solve(name,params,stages=[1300,1900,2250],save=True):
    state=np.asarray(params,dtype='d')
    for j,n in enumerate(stages):
        im,space,kp,d,sp,sd=check(name,state,n,'match',False,True)
        ab=match(sp,sd,kp,d,n*[.356,.138,.086,.043,.034][min(j,4)],[.831,.849,.891,.902,.904][min(4,j)])
        if len(ab)<10:print(name,'too few landmarks',len(ab),flush=True);break
        a,b=ab.T
        pp=np.round(sp[a]).astype('i')
        v=space[pp[:,1],pp[:,0]]
        good=(v!=0.).any(axis=1)
        wh=(im.shape[1],im.shape[0]);p=kp[b[good]]
        cn,res=refine(state,wh,v[good],p,scale=[22.,9.,5.2,4.4,3.3][min(j,4)],mode=int(j>0))
        print(name,j,len(ab),len(v[good]),np.round(cn,4),np.sum(res<n*.004),np.sum(res<n*.015),flush=True)
        if np.sum(res<n*.015)<max(16,.11*len(ab)):break
        state=cn
    if save:
        check(name,state,542,'fit')
        np.save(q/(str(name)+'-params.npy'),state)
    return state
cases={
'175879204':[0.,-11.86,1.62,0.,65.35,0.,.782,0.,0.,0.,0.],
'175879188':[0.,-14.431,1.66,180.,69.,0.,.797,0.,0.,0.,0.],
'175879189':[0.,-6.,1.64,0.,24.,0.,.797,0.,0.,0.,0.],
'197452340':[0.,-4.9,1.64,0.,36.41,0.,.707,0.,0.,0.,0.],
'62125746':[0.,-26.47,1.53,-90.,90.,0.,.979,0.,0.,0.,0.],
'62232348':[0.,-26.387,1.58,-90.,90.,0.,.466,0.,0.,0.,0.],
}
if __name__=='__main__':
    for k in sys.argv[2:] or list(cases):
        if sys.argv[1]=='initial':check(k,cases[k],456)
        if sys.argv[1]=='solve':solve(k,cases[k])

