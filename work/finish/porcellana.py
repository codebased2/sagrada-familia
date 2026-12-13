"""Secondary colour for the visitor under the red glass. The filmed camera and
the actual phone corners carry this grade through the move. Keep glass and screen clear."""
import json,cv2 as cv,numpy as np
from pathlib import Path
points=json.loads(Path(__file__).with_name('mirallJ.json').read_text())
def s(v):
    v=np.clip(v,0.,1.)
    return v*v*(3.-2.*v)
def warm(n,src):
    h,w=src.shape[:2]
    scale=w/3840.
    _,tel,hair,*_=points['n'+str(n)]
    a=np.array(tel,dtype='f')[:4,:2]*scale
    b=np.array(hair,dtype='f')[:4,:2]*scale
    x,y=a[0]
    r=a[1,0]-x
    x0=max(0,int(x-1.43*r))
    y0=max(0,int(min(y-.62*r,b[0,1]+.19*r)))
    x1=min(w,int(b[1,0]+r*.93))
    if y0>=h-1:return src
    patch=src[y0:h,x0:x1]
    rgb=patch.astype('f')*(1./65535.)
    yy,xx=np.ogrid[y0:h,x0:x1]
    yy=yy.astype('f');xx=xx.astype('f')
    phone=np.zeros((h-y0,x1-x0),'uint8')
    cv.fillConvexPoly(phone,np.int32(a-[x0,y0]),255)
    maskcv=cv.GaussianBlur(phone,(0,0),max(1.,.015*r))
    L=s((yy-y+.264*r)/(.273*r))*s((xx-x+1.25*r)/(.578*r))*s((x+1.848*r-xx)/(.353*r))
    H=s((yy-b[0,1]-.274*r)/(.476*r))*s((xx-b[0,0]+.742*r)/(.434*r))*s((b[1,0]+.38*r-xx)/(.569*r))
    red,green,blue=rgb.transpose(2,0,1)
    strength=np.maximum(L,H)*s((red-green-.056)/.194)*s((red-blue-.043)/.204)
    strength*=1.-maskcv*(1./255.)
    # Lower chroma while returning a little amber to the dyed light on the neck.
    over=(red-.60*green-.40*blue)*strength
    red-=over*.235
    green+=over*.109
    blue+=over*.049
    patch[:]=np.clip(rgb*65535.+.5,0.,65535.).astype('uint16')
    return src
