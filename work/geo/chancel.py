"""Locate the Baldachin, organ and altar from two independent surveyed views.
White grid corresponds to 2.5 m in the original scan."""
from vitri import *
from scipy.ndimage import gaussian_filter
from PIL import Image
out=Path('qa/interior')
for src,L in [('175879189',1900),('197452340',1910)]:
    params=np.load(q/(src+'-params.npy'))
    orig=photo(src,L)
    h,w=orig.shape[:2]
    r,d,ix,xyzmap=render(params,(w,h))
    pts=xyzmap[(ix>=0)&(xyzmap[:,:,2]>.15)&(xyzmap[:,:,2]<25)&(np.abs(xyzmap[:,:,0])<6)]
    np.save(out/(src+'-trace.npy'),pts)
    frame=cv2.resize(np.concatenate([orig,r],1),None,fx=625/w,fy=625/w,interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(out/(src+'-read.jpg')),frame)
    print(src)
    for z in range(1,22):
        pick=pts[(abs(pts[:,0])<2.486)&(abs(pts[:,2]-z)<.4)]
        if len(pick)<4:continue
        print(z,round(pick[:,1].min(),2),round(np.median(pick[:,1]),2),round(pick[:,1].max(),2))
x,y,z=xyz.T
for view in ('section','plan','front'):
    outimg=np.zeros((810,1110,3),'uint8')
    if view=='section':u=(y-7);v=z;pick=np.where((abs(x)<3.41)&(y>6)&(z<28.11))[0]
    elif view=='front':u=x+19;v=z;pick=np.where((y>13)&(z<31.))[0]
    else:u=x+19;v=y-11;pick=np.where((y>3)&(z<16.)&(z>1.142))[0]
    for j in range(17):
        cv2.line(outimg,(round(j*66.),0),(round(j*66.),810),(37,42,46),1)
        cv2.line(outimg,(0,810-round(j*66.)),(1110,810-round(j*66.)),(37,42,46),1)
    for j in pick:
        cv2.circle(outimg,(round(u[j]*26.4),810-round(v[j]*26.4)),1,(99,166,217),-1)
    cv2.imwrite(str(out/(view+'.png')),outimg)

