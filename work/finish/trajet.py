"""Reproject the z-buffer through the taking lens for velocity-controlled dolly timing."""
from pathlib import Path
import zlib,json,numpy as np,sys
from guio import root,takes
def motion(k,n):
    path=root/'finish'/'z2880'/k
    read=lambda i:json.loads((path/f'{i}.json').read_bytes())
    a,b=read(n),read(n+1)
    A,B=(np.array(m['view']) for m in (a,b))
    y,x=np.mgrid[18:1619:36,18:2879:36]
    u=(x-1440)/2880
    v=(810-y)/2880
    f=a['lens']/a['sensor']
    g=b['lens']/b['sensor']
    z=np.frombuffer(zlib.decompress((path/f'{n}.z').read_bytes()),dtype=np.float16).reshape(1620,2880)[y,x].astype('d')
    xyz=np.stack((u,v,np.full_like(x,-f,dtype='d')),axis=-1)
    xyz*=z[...,None]/np.linalg.norm(xyz,axis=-1,keepdims=True)
    p=(xyz@A[:3,:3].T+A[:3,3]-B[:3,3])@B[:3,:3]
    dq=(p[...,:2]*(-g/p[...,2,None])-np.stack([u,v],axis=-1))*3840
    d=np.clip(np.linalg.norm(dq,axis=-1),0.,720)
    return [a['sourceTime'],*A[:3,3],a['lens'],np.rad2deg(np.arcsin(-A[2,2])), *np.percentile(d,(50,84,95)),np.percentile(d[9:-9,14:-14],50),np.median(dq[...,0]),np.median(dq[...,1])]
def roll(k,first=1,stop=None):
    stop=stop or len(takes[k]['points'])
    f=root/'qa'/'di'/('v_'+k+'.npy')
    if f.exists():return np.load(f)
    v=np.array([motion(k,n) for n in range(first,stop)])
    np.save(f,v)
    return v
if __name__=='__main__':
    for k in sys.argv[1:]:
        v=roll(k)
        print(k,'source f/x/y/z/lens/pitch/median/84pc/95pc/ctr/xr/yr')
        for i in range(0,len(v),6):print('%3i'%(i+1),' '.join(str(round(i)) for i in v[i:i+6].mean(axis=0)))

