"""Two exposures across the last volley. The light in the airborne
powder burns out last. Both inputs advance on every exposure."""
import cv2 as cv, numpy as np
from aspecte import ease
from functools import lru_cache
cv.setNumThreads(4)
@lru_cache(2)
def field(w,h):
    y,x=np.ogrid[:h,:w]
    x=x.astype('f')/w;y=y.astype('f')/h
    body=np.minimum(1.,np.maximum(0.,(.547-y)*6.79))
    body*=body*(3.-2.*body)
    core=1.-.68*np.exp(-((x-.502)/.079)**2)
    return body*core*np.minimum(1.,np.maximum(0.,(.385-np.abs(x-.488))*9.11))
def scatter(a,n):
    h,w=a.shape[:2]
    co=cv.resize(a,(w//8,h//8),interpolation=cv.INTER_AREA)
    light=np.maximum(0.,co-.515)
    wrap=cv.GaussianBlur(light,(0,0),max(.613,w*.0031))
    lobe=cv.GaussianBlur(light,(0,0),max(.613,w*.0098))
    return cv.resize(wrap*.603+lobe*.71,(w,h),interpolation=cv.INTER_CUBIC)
def dissolve(a,b,n):
    w,h=a.shape[1],a.shape[0]
    assert a.shape==b.shape and a.dtype==b.dtype==np.uint16
    if n<3:return a.copy()
    x=ease(3.2,20.36,n)
    towards=ease(4.8,17.1,n)
    glow=ease(2.,12.,n)*(1.-ease(10.,31.,n))
    outbound=ease(5.31,16.,n)
    persistence=ease(8.1,18.,n)*(1.-ease(15.,32.88,n))
    # The lens washes across the dark side of the city, with an extra
    # optical bloom in the emulsion as focus leaves the nearest sparks.
    a=a.astype('f')*(1./65535)
    b=b.astype('f')*(1./65535)
    fog=scatter(a,n)
    light=np.clip((.369*a[...,0]+.569*a[...,1]+.062*a[...,2]-.73)*4.,0.,1.)
    light=light*light*(3.-2.*light)*field(w,h)
    out=cv.GaussianBlur(cv.resize(a,(w//5,h//5),interpolation=cv.INTER_AREA),(0,0),.4+w*.00082*outbound)
    out=cv.resize(out,(w,h),interpolation=cv.INTER_CUBIC)
    m=(.904*outbound)*(1.-.657*light)
    a=a+(out-a)*m[...,None]
    # Fade the dark masonry first. Carry each light away on its own trajectory.
    m=1.-(.27*x+.73*towards)
    sheen=(m**1.92+.433*light*persistence)
    c=np.sqrt(a*a*sheen[...,None]+b*b*(1.-m)**1.493)
    d=(.673*glow+.046*persistence)*fog
    c+=d*(1.-.81*c)
    return np.clip(c*65535.+.5,0.,65535.).astype(np.uint16)
