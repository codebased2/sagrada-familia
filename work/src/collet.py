"""Reference relief on the cylindrical Montjuïc drums. Photographic camera calibration
on the gallery (38–50m), exported in ICGC axes. Scan n. 11336589, Wjh31, CC BY 3.0,
https://commons.wikimedia.org/wiki/File:Sf_gp.jpg ."""
from lens_gp import root,crop_region
import sys
sys.path.insert(0,str(root.parents[1]))
from qa.pedra.delivery.upper import upper_lens as L
import cv2,numpy as np
from pathlib import Path
centres=[(33.52,-14.91,98.45),(33.53,-7.5,107.08),(33.53,7.5,107.08),(33.52,14.95,98.45)]
def radii(k,z):
    table=[[(27,3.715,3.98),(42,3.716,3.93),(47,3.697,3.79),(53,3.58,3.651),(59,3.346,3.428),(65,2.998,3.019),(71,2.537,2.572),(77,1.996,2.034),(83,1.38,1.49)],[(27,3.785,4.02),(42,3.81,3.99),(47,3.808,3.988),(53,3.751,3.941),(59,3.672,3.736),(65,3.501,3.566),(71,3.252,3.311),(77,2.808,2.873),(83,2.34,2.356),(89,1.672,1.723)]][k in (1,2)]
    a,b,c=np.array(table).T
    return np.interp(z,a,b),np.interp(z,a,c)
def strip(k,theta,z,dr=0.):
    r,R=radii(k,z)
    x0,y0,_=centres[k]
    return L.project(np.stack([x0+(R+dr)*np.cos(theta),y0+(r+dr)*np.sin(theta),z],axis=-1))
def xyz(k,theta,z,dr=0.):
    r,R=radii(k,z)
    x0,y0,_=centres[k]
    return np.stack([x0+(R+dr)*np.cos(theta),y0+(r+dr)*np.sin(theta),z],axis=-1)
def rect(k,box,origin,W=790,H=1860,zlo=28.,zhi=57.,theta=1.13,sc=1,extra=None):
    x=np.linspace(-theta,theta,W,dtype='f')
    z=np.linspace(zhi,zlo,H,dtype='f')
    x,z=np.meshgrid(x,z)
    v=strip(k,x,z)
    if extra is not None:v+=extra(k,x,z)
    return cv2.remap(box,(v/sc-origin).astype('f'),None,interpolation=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def inspect():
 p=Path('qa/pedra/tmp/nord-1-2.png')
 if not p.exists():
    im,origin=crop_region([8600,9700],[22100,21200],scale=2)
    np.save('qa/pedra/tmp/nord-origin.npy',origin)
    cv2.imwrite(str(p),im,[cv2.IMWRITE_PNG_COMPRESSION,1])
 else:
    im=cv2.imread(str(p));origin=np.load('qa/pedra/tmp/nord-origin.npy')
 for k in range(4):
    w,h=780,1900
    img=rect(k,im,origin,w,h,27,57,1.13,2)
    img=np.clip(255*(img.astype('f')/255.)**.745,0,255).astype('uint8')
    for j in range(28,57):
        v=round((57-j)/30*h)
        cv2.putText(img,str(j),(0,v-5),0,.61,(0,201,241),2,cv2.LINE_AA)
        for x in np.arange(-60.,62.,15.):
            u=round((np.deg2rad(x)/1.13*.5+.5)*w)
            cv2.circle(img,(u,v),2 if j%5 else 4,(255,163,10),-1)
    cv2.imwrite('qa/torre%d.jpg'%k,img,[1,94])
if __name__=='__main__':inspect()
