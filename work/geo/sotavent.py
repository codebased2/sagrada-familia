"""Shortlist directional daylight for the final camera using the scene
transform and original HDR sources. The same rays drive the Cycles World.
Spherical coordinates use the Blender environment convention and millimetres
at a 36 mm gate.
"""
from pathlib import Path
from math import pi
import numpy as np,cv2 as c,json,sys
import PyOpenColorIO as ocio
p=Path(__file__).resolve().parents[1]
props=json.load(open(p/'surf/nuvols/data.json'))
config=ocio.Config.CreateFromFile(str(p/'apps/Blender.app/Contents/Resources/4.5/datafiles/colormanagement/config.ocio'))
src='Linear Rec.709'
view=ocio.DisplayViewTransform(src=src,display='sRGB',view='AgX')
group=ocio.GroupTransform()
group.appendTransform(ocio.LookTransform(src=src,dst=src,looks='AgX - Medium High Contrast'))
group.appendTransform(view)
agx=config.getProcessor(group).getDefaultCPUProcessor()
def camera(position,target,lens,width):
    z=np.array(target)-np.array(position);z=z/np.linalg.norm(z)
    x=np.cross(z,[0,0,1]);x=x/np.linalg.norm(x);y=np.cross(x,z)
    h=round(width*.5625)
    a,b=np.meshgrid((np.arange(width)+.5)/width-.5,(.5*h-.5-np.arange(h//2))/width)
    d=36.*(x*a[:,:,None]+y*b[:,:,None])+z*lens
    return d/np.linalg.norm(d,axis=-1,keepdims=True)
def atlas(d,name,north,wind=(.0,.0),scale=1.2,grade=(.68,.74,.87),haze=(.501,.602,.699),spread=.08,expo=-.231):
    med,mx,az,h=props[name];img=files[name];a,b,z=d.transpose((2,0,1));q=z.clip(0.)
    A=(a+wind[0]*q);B=(b+wind[1]*q)
    u=.5-np.arctan2(B,A)/(2*pi)-(az-north)/360.
    v=.5-np.arctan2(z*scale,np.hypot(A,B))/pi
    m,n=img.shape[:2]
    sample=c.remap(img,np.float32(u*n-.5),np.float32(v*m-.5),c.INTER_LINEAR,borderMode=c.BORDER_WRAP)
    val=np.minimum(sample/med,6.)*np.array(grade)
    t=(q/spread).clip(0,1);t=(t*t*(3-2*t))[:,:,None]
    cloudy=(.84*val+np.array(grade)*.16)*t+np.array(haze)*(1.-t)
    out=np.array(cloudy*2**expo,dtype='f',order='C')
    agx.applyRGB(out.reshape(-1,3))
    out=(out*255+.5).clip(0,255).astype('uint8')[:,:,::-1]
    dark=np.uint8(np.array([146,118,105]))
    return out
files={k:c.imread('surf/nuvols/'+k+'.hdr',c.IMREAD_UNCHANGED)[:,:,::-1].copy() for k in props if k.endswith('4k')}
if __name__=='__main__':
    day=camera((288.061,-256.984,128.986),(-.01,-11.703,75.681),31.062,370)
    early=camera((162.21,-254.839,95.436),(0.,-16.129,89.317),29.132,370)
    pics=[]
    for k in files:
        for h in [-96.,-68.,-46.,-25.,8.]:
            side=atlas(day,k,h,wind=(.22,-.11),scale=1.56,grade=(.581,.612,.739),haze=(.659,.655,.693),spread=.086,expo=-.232)[:80]
            night=atlas(early,k,h,wind=(-.45,.14),scale=1.56,grade=(.173,.149,.237),haze=(.318,.292,.384),spread=.095,expo=.43)
            side=c.copyMakeBorder(side,0,25,0,0,c.BORDER_CONSTANT,value=(32,26,18))
            c.putText(side,k.split('_')[0]+' '+str(int(h)),(6,98),0,.5,(241,232,220))
            pics.append(np.hstack([night,side[:len(night)]]))
    c.imwrite('qa/hdr_direction.jpg',np.vstack(pics))

