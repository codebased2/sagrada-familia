"""The crowd layer stays on the editorial machine. Register the last fraction of
the tilt with the lens and the two tracked, moving objects in the previous negative."""
import json
import cv2 as cv
import numpy as np
from pathlib import Path
from functools import lru_cache
cv.setNumThreads(4)
poses=json.loads(Path(__file__).with_name('projeccio.json').read_text())
def ease(x):
    a=np.clip(x,0.,1.)
    return a*a*(3.-2.*a)
@lru_cache(4)
def strip(i,read,w,h):
    # The source is always native 4K 4:4:4.
    c=read('DM10',60,w,h) if i=='n60' else read('M10',int(i),w,h)
    return c[int(h*.647):,int(w*.3):int(w*.875)].copy()
def visitor(n,raw,read):
    dest='n'+str(n)
    f,phone,head=poses[dest][:3]
    h,w,_=raw.shape;sc=w/3840
    x0=int(w*.3);x1=int(w*.875);y0=int(h*.647)
    y,x=np.mgrid[y0:h,x0:x1].astype(np.float32)
    X=(x+.5)/sc-.5;Y=(y+.5)/sc-.5
    phx,phy,_=phone[-1]
    hx,hy,_=head[-1]
    dh=(head[1][0]-head[0][0])/646.
    dt=(phone[1][0]-phone[0][0])/316.
    # A soft travelling holdout only in the area occupied by the visitor.
    # It follows the contour of the top knot, the fingers and the phone.
    head_u=(X-hx)/dh;head_v=(Y-hy)/dh
    hand_u=(X-phx)/dt;hand_v=(Y-phy)/dt
    maskA=np.minimum(np.minimum(head_u+571,365-head_u),head_v+424)
    maskB=np.minimum(np.minimum(hand_u+387,390-hand_u),hand_v+197)
    matte=ease(np.maximum(maskA,maskB)/78.)
    # Use each object's own perspective transform, pivot in the occlusion.
    r=ease((X+.182*(Y-phone[1][1])-phone[1][0]-max(5.,14.+24.*(977.-f)))/42.)
    r+=ease((f-977.57)/.54)*(1.-r)
    def remap(i):
        def path(j):
            a=np.asarray(poses[dest][j],np.float32)[:4,:2].copy()
            b=np.asarray(poses[i][j],np.float32)[:4,:2].copy()
            xx=cv.perspectiveTransform(np.stack((X,Y),axis=-1),cv.getPerspectiveTransform(a,b))
            return xx
        a=path(1);a+=r[...,None]*(path(2)-a)
        a=(a+.5)*sc-.5
        a[...,0]-=x0;a[...,1]-=y0
        rgb=cv.remap(strip(i,read,w,h),a,None,cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
        return rgb.astype(np.float32),ease((h-y0-1-a[...,1])/(22.*sc))
    # The camera shutter on the phone has just gone black. Keep its return clean.
    if n<63:
        layer,_=remap('n60')
    else:
        b=max(975,int(f))
        layer,_=remap(str(b))
        if f>b:
            right,valid=remap(str(b+1))
            layer+=(right-layer)*(ease((f-b-.12)/.77)*valid)[...,None]
    ret=raw.copy()
    z=ret[y0:h,x0:x1]
    z[:]=np.clip(z+(layer-z)*matte[...,None]+.5,0,65535).astype(np.uint16)
    return ret
