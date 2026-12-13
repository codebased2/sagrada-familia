"""Native 16-bit bridge between the digital negative and the finish.
Samples are full-range gamma-encoded sRGB; each HDR sky is AgX printed in scene linear."""
import os,json,sys,time,ctypes as cp,math,zlib
from pathlib import Path
import numpy as np
from functools import lru_cache
from guio import root,takes,FPS
path=root/'finish'
props=json.loads((root/'surf/nuvols/data.json').read_text())
def rgbx(x):
    rgba=np.empty((*x.shape[:-1],4),np.float16)
    rgba[...,:3]=x
    rgba[...,3]=1.
    return rgba
def generateLut():
    import PyOpenColorIO as ocio
    config=ocio.Config.CreateFromFile(str(root/'apps/Blender.app/Contents/Resources/4.5/datafiles/colormanagement/config.ocio'))
    display='sRGB';src='Linear Rec.709'
    group=ocio.GroupTransform()
    group.appendTransform(ocio.LookTransform(src=src,dst=src,looks='AgX - Medium High Contrast'))
    group.appendTransform(ocio.DisplayViewTransform(src=src,display=display,view='AgX'))
    agx=config.getProcessor(group).getDefaultCPUProcessor()
    levels=np.linspace(0.,4.,65,dtype=np.float32)**2
    B,G,R=np.meshgrid(levels,levels,levels,indexing='ij')
    x=np.stack([R,G,B],axis=3)
    agx.applyRGB(x.reshape(-1,3))
    return rgbx(x)
@lru_cache(None)
def matrix():
    p=path/'AgX.npy'
    if not p.exists():np.save(p,generateLut())
    return np.load(p)
@lru_cache(4)
def dome(name):
    import cv2 as c
    c.setNumThreads(2)
    sky=name+'_puresky_4k'
    f=root/'surf/nuvols'/(sky+'.hdr')
    a=c.imread(str(f),c.IMREAD_UNCHANGED)
    assert a is not None,f
    level=props[sky][0]
    # Soft high-end clip keeps a photograph's source disc from blooming over the tower.
    return rgbx(np.minimum(a[:,:,::-1]/level,23.))
class Machine:
    def __init__(self,w=3840,h=2160):
        self.w=w;self.h=h
        self.sky=[None,None]
        m=cp.CDLL(str(root/'apps/llum.dylib'))
        self.m=m;P=cp.c_void_p;I=cp.c_int
        m.create.argtypes=[I,I,cp.c_char_p,P]
        m.skyDome.argtypes=[I,I,I,P]
        m.expose.argtypes=[P,P,P,P]
        m.setTitle.argtypes=[P]
        m.raw.restype=P;m.printPtr.restype=P
        assert m.create(w,h,str(path/'llum.metal').encode(),matrix().ctypes.data)==0
        def mapbuf(f):
            c=(cp.c_uint16*(w*h*3)).from_address(f())
            return np.ctypeslib.as_array(c).reshape((h,w,3))
        self.src=mapbuf(m.raw);self.dst=mapbuf(m.printPtr)
    def titles(self,img):
        assert img.flags.c_contiguous and img.dtype==np.uint8 and img.shape==(self.h,self.w,4)
        self.m.setTitle(img.ctypes.data)
    def expose(self,params,z,skies,src=None):
        assert params.shape==(20,4) and params.flags.c_contiguous and params.dtype=='f'
        for i,item in enumerate(skies):
            if item!=self.sky[i]:
                sky=dome(item)
                assert self.m.skyDome(i,sky.shape[1],sky.shape[0],sky.ctypes.data)==0
                self.sky[i]=item
        assert z is None or len(z)==2880*1620*2
        if src is not None:assert src.dtype==np.uint16 and src.shape==self.src.shape and src.flags.c_contiguous
        assert self.m.expose(None if src is None else src.ctypes.data,z,params.ctypes.data,None)==0
        return self.dst
def plate(key,n,over=None):
    folder=path/'z2880'/(over or key)
    params=np.zeros((20,4),dtype='f')
    params[9,0]=-1
    if (folder/f'{n}.json').exists():
        meta=json.loads((folder/f'{n}.json').read_bytes())
        z=zlib.decompress((folder/f'{n}.z').read_bytes())
        params[:3,:3]=np.array(meta['view'])[:3,:3].T
        params[2,:3]*=-1
        params[0,3]=meta['lens']
        params[13,3]=meta['view'][2][3]
        params[1,3]=meta['focus']
        params[2,3]=meta['iso']
        params[3]=[*meta['sun'],meta['power']]
        params[9,0]=0
    else:
        assert key in ('DG06','DD09','DM10') and not over,(key,n,folder)
        z=None
    ref=takes[key]
    params[4,:3]=[(n+ref['start']-1)/FPS,ref['points'][n-1][0],n+ref['start']]
    return params,z
if __name__=='__main__':
    m=Machine(960,540)
    p,z=plate('DA03',25)
    p[9]=1,1,1,0;p[12]=.1,.8,1.,.003;p[11]=0.,1.,.06,1.;p[15,0]=1.
    p[5]=0,0,0,1.6;p[6]=0,0,0,1.;p[7]=1.,1.,1.,.95;p[8]=.5,.58,.7,.11
    m.src.fill(30000)
    for j in range(3):
        t=time.perf_counter()
        a=m.expose(p,z,['farm_field','sunflowers'])
        print(j,time.perf_counter()-t,a.min(),a.max(),a.mean(),flush=True)

