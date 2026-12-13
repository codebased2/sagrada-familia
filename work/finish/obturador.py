"""Additional shutter smearing on the edge of the fast dolly.
Keep the focal plane on the cart. The velocity is relative to the centre of the shot."""
import numpy as np
import cv2 as cv
cv.setNumThreads(4)
def smooth(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)
def edge_shutter(n,raw):
    h,w=raw.shape[:2]
    sc=w/3840.
    strength=smooth((n-14.5)/4.7)*(1.-smooth((n-24.)/6.07))
    if strength<.005:return raw
    cutoff=np.interp(n,[15,18,21,25,29,31],[.109,.237,.337,.469,.484,.46])
    span=round((cutoff+.091)*w)
    velocity=np.interp(n,[15,19,21,23,25,27,31],[17.,38.,49.,37.,35.,23.,12.])
    alpha=.888*strength*smooth((cutoff+.045-np.arange(span,dtype='f')/w)/.189)
    x,y=[max(1,round(v*sc*.5)) for v in (velocity,velocity*.201)]
    ret=raw.copy()
    a=raw[:,:span]
    near=cv.boxFilter(a,-1,(2*x+1,2*y+1),borderType=cv.BORDER_REFLECT101)
    far=cv.GaussianBlur(near,(0,0),max(.4,x*.32),sigmaY=max(1.,.92*y))
    ret[:,:span]=(a+(far.astype('f')-a)*alpha[None,:,None]+.5).astype('uint16')
    return ret
