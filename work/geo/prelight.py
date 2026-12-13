"""Bake low-frequency transfer in mesh space. Normalize a degree-two
reconstruction of an unoccluded diffuse hemisphere against the true probe,
so the material factor can tint secondary fibre scatter without multiplying
the direct-light response twice. Compare with the reference cosine integral.
"""
import os,sys,tempfile,subprocess,hashlib,time
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
import cv2,numpy as np
root=Path(__file__).resolve().parents[1]
place=root/'qa'/'irradiance'
place.mkdir(parents=True,exist_ok=True)
cv2.setNumThreads(1)
def basis(d):
    x,y,z=d.T
    return np.stack([x*0+.2820947918,.4886025119*y,.4886025119*z,.4886025119*x,1.0925484306*x*y,1.0925484306*y*z,.3153915653*(3*z*z-1),1.0925484306*x*z,.5462742153*(x*x-y*y)],1)
def transfer(v,f,rays=72,length=.126,epsilon=.00025,workers=6,flip=False):
    v=np.ascontiguousarray(v,dtype='f');f=np.ascontiguousarray(f,dtype='i')
    assert f.ndim==2 and f.shape[1]==3 and v.shape[1]==3
    assert f.min()>=0 and f.max()<len(v)
    with tempfile.TemporaryDirectory(dir=place) as td:
        ob=Path(td)/'sample.bin';dest=ob.with_name('transfer.bin')
        with ob.open('wb') as w:
            np.array([len(v),len(f)],dtype='i').tofile(w)
            v.tofile(w);f.tofile(w)
        subprocess.run([str(root/'apps'/'transfer'),str(ob),str(dest),str(rays),str(length),str(epsilon),str(workers),str(int(flip))],check=True)
        val=np.fromfile(dest,'f').reshape(len(v),10)
    assert np.isfinite(val).all()
    return val
def test():
    v=[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0),(0,0,0)]
    f=[(4,i,(i+1)%4) for i in range(4)]
    q=transfer(v,f,rays=4096)
    err=np.abs(q[4,:9]-basis(np.asarray([[0,0,1.]]))[0]*[1,2/3,2/3,2/3,.25,.25,.25,.25,.25])
    assert err.max()<.00042,err
    # Screen one side of the sky over the central point.
    v.extend([(0.,-1.,.006),(1.,-1.,.006),(1.,1.,.006),(0.,1.,.006)])
    f.extend([(5,6,7),(5,7,8)])
    w=transfer(v,f,rays=4096)
    assert w[4,3]<-.06 and w[4,0]<.186 and w[4,9]<.962,w
    print('Uniform sky: error',err.max(),'West opening: accessibility',w[4,0]/.2820948,'x moment',w[4,3],flush=True)
def project(src):
    import OpenEXR
    hdr=OpenEXR.File(str(src)).channels()['RGB'].pixels
    if hdr is None:raise ValueError(src)
    h,w=hdr.shape[:2]
    y,x=np.mgrid[:h,:w].reshape(2,-1)
    rgb=hdr.reshape(-1,3)
    assert np.isfinite(rgb).all()
    theta=(x+.5-w*.5)*2*np.pi/w;el=(h*.5-.5-y)*np.pi/h
    omega=np.stack([np.sin(theta)*np.cos(el),np.cos(theta)*np.cos(el),np.sin(el)],1)
    area=np.cos(el)*(np.pi**2*2/(h*w))
    # Only the broad irradiance is retained, never the sharp disk itself.
    # The hard source is already handled accurately by Cycles.
    high=np.percentile(rgb,99.72)
    radiance=np.clip(rgb,0.,max(.24,high*1.86))
    coeff=basis(omega).T@(area[:,None]*radiance)
    return coeff,high
def frontback(v,F):
    u=v[F]
    n=np.cross(u[:,1]-u[:,0],u[:,2]-u[:,0])
    z=u.mean(1)
    good=(z[:,2]>.56)&(z[:,2]<.74)&(np.abs(z[:,0])<.092)&(z[:,1]>.031)
    v=n[good,1].sum()/np.maximum(.0001,np.abs(n[good,1]).sum())
    print('Back orientation',np.round(v,2),flush=True)
    return v<0
def wardrobe(name):
    data=np.load(root/'guests'/(name+'.npz'))
    v=data['co'];f=data['f']
    key=hashlib.sha1(v).hexdigest()[:10]
    flip=frontback(v[14],f)
    values=[]
    for j in [13,6,17]:
        dest=place/(name+'_'+key+'_'+str(j)+'.npy')
        if dest.exists():x=np.load(dest)
        else:
            x=transfer(v[j],f,rays=52,length=.092,epsilon=.00038,workers=7,flip=flip)
            np.save(dest,x)
        values.append(x)
    x=np.mean(values,0)
    print(name,'Visibility',np.percentile(x[:,0]/.2820947918,[0,10,50,90,100]),flush=True)
    probe=place/(name+'_CotaE.exr')
    if not probe.exists():return
    L,high=project(probe)
    print(name,'Environment',L[0]*.2820947918,'clip',high,flush=True)
    rad=x[:,:9]@L
    ref=np.maximum(.019,L[0]*.2820947918)
    # The shear of small fibres in folds changes reflectance. Exposure to
    # the shop sky sets their dust colour, and blue rim sheen in open folds.
    sensitivity=np.clip(rad/ref,.0,1.91)
    h=np.clip(x[:,0]/.2820947918,.0,1.)
    shade=np.clip(.37+.41*h+.22*x[:,9],.35,1.)
    lint=np.clip(rad,.0,.53)*(.41+.59*x[:,9:10])
    weave=np.clip(.92+.23*(sensitivity.mean(1)-.41),.817,1.179)
    bake=place/(name+'_bake.npz')
    np.savez_compressed(bake,shadow=shade.astype('f'),fibre=lint.astype('f'),dust=weave.astype('f'),sh=L)
    print('Stored',bake, np.percentile(lint,[1,50,98]),flush=True)
if __name__=='__main__':
    test()
    for a in ('oficial','ajustador'):wardrobe(a)

