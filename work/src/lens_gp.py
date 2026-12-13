from pathlib import Path
from functools import lru_cache
import numpy as np
root=Path(__file__).resolve().parents[1]/'qa/pedra'
@lru_cache(100)
def calib(name='Sf_gp'):
    a=np.load(root/'delivery/cameras'/(name+'.npz'))
    return {k:a[k] for k in ['K','R','t','D','C','h','w','path']}
def project(xyz,name='Sf_gp'):
    a=calib(name);p=np.asarray(xyz)@a['R'].T+a['t'];q=p[...,:2]/p[...,2:]
    r2=(q*q).sum(-1,keepdims=True)
    disp=1+r2*a['D'][0]+r2**2*a['D'][1]
    return disp*q*a['K'][0,0]+a['K'][:2,2]
def unproject(xy,z,name='Sf_gp'):
    a=calib(name)
    uv=(np.asarray(xy)-a['K'][:2,2])/a['K'][0,0]
    xy=uv.copy()
    for i in range(9):
        rr=(xy*xy).sum(-1,keepdims=True)
        xy=uv/(1+a['D'][0]*rr+a['D'][1]*rr**2)
    axis=np.concatenate((xy,np.ones_like(xy[...,:1])),axis=-1)@a['R']
    return a['C']+axis*((np.atleast_1d(z)-a['C'][0])/axis[...,0])[...,None]
def crop_region(first,second,name='Sf_gp',scale=1,format='rgb'):
    # Compact rectangular regions decoded by libjpeg, for study and relief data only.
    import cv2,subprocess as sp
    a=calib(name)
    p=np.maximum(np.floor(np.minimum(first,second)/scale/16).astype(int)*16,0)
    q=np.minimum(np.ceil(np.maximum(first,second)/scale/16).astype(int)*16,np.ceil(np.array([a['w'],a['h']])/scale).astype(int))
    b=sp.run(['djpeg','-scale',f'1/{scale}','-crop','%dx%d+%d+%d'%(*(q-p),*p),str(root/str(a['path']))],check=True,stdout=sp.PIPE).stdout
    return cv2.imdecode(np.frombuffer(b,'uint8'),cv2.IMREAD_COLOR if format=='rgb' else cv2.IMREAD_GRAYSCALE),p
if __name__=='__main__':
 import cv2
 for i,s in enumerate([-1,1]):
    pts=project([[x,y*s,z] for x in [33.,39.] for y in [16,30] for z in [0,23]])
    im,origin=crop_region(pts.min(0)-50,pts.max(0)+50,scale=2)
    for z in range(0,22,2):
        for y in range(17,30,2):
            u,v=np.rint(project([38.,s*y,z])/2-origin).astype(int)
            cv2.circle(im,(u,v),5,(0,60,210),3)
            if y==17 or z==2:cv2.putText(im,str(z if y==17 else y),(u,v),0,.94,(0,188,251),2)
    cv2.imwrite('qa/lat%d.jpg'%i,cv2.resize(im,None,fx=.415,fy=.415,interpolation=cv2.INTER_AREA))

def flattened():
    import cv2
    for j,x0 in enumerate([39.24,39.788]):
        y0=24*(-1 if j==0 else 1)
        p=project([[x0,y,z] for y in [y0-9,y0+9] for z in [-.1,23.]])
        im,origin=crop_region(p.min(0)-32,p.max(0)+32,scale=2)
        iy,ix=np.mgrid[22.:0.0:-1/53,y0-8.:y0+8.:1./53.]
        q=project(np.stack((np.full_like(ix,x0),ix,iy),-1))
        co=(q/2-origin).astype('f')
        A=cv2.remap(im,co,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        A=np.clip((A.astype('f')/255)**.693*285.,0,255).astype('B')
        for y in range(y0-8,y0+8):
            for z in range(1,23):
                x=round((8+y-y0)*53);v=round((22-z)*53)
                cv2.circle(A,(x,v),1,(11,227,211),-1)
                if y==y0-7 or z in [2,11,20]:cv2.putText(A,str(z if y==y0-7 else y),(x+1,v-2),0,.36,(27,193,235),1,cv2.LINE_AA)
        cv2.imwrite('qa/rect%d.jpg'%j,A)

