import numpy as np, cv2
from pathlib import Path
P=Path('guests/interiors')
a=np.load(P/'world.npy')
b=np.load(P/'survey.npz')
f=b['f'];c=a[f].mean(axis=1)
def diagram(im,axes,box,units=6):
    x,y=axes
    w,h=box
    s=np.zeros((round(units*h),round(units*w),3),dtype=np.uint8)
    s[:]=(18,18,16)
    def pl(x,y):return np.column_stack((np.round(units*(w*.5+x)),np.round(units*(h*.5-y)))).astype(np.int32)
    for d in np.arange(-h/2,h/2,7.5):
        for p,q in [((d,-h/2),(d,h/2)),((-w/2,d),(w/2,d))]:
            if abs(d)<.001:v=(81,87,104)
            else:v=(47,36,31)
            p,q=pl(np.array([p[0],q[0]]),np.array([p[1],q[1]]))
            cv2.line(s,p,q,v,1,cv2.LINE_AA)
    v=pl(x,y)
    mask=np.logical_and((v>=0).all(axis=1),(v<np.array([s.shape[1],s.shape[0]])).all(axis=1))
    vp=v[mask]
    count=np.bincount(vp[:,1]*s.shape[1]+vp[:,0],minlength=s.shape[0]*s.shape[1])
    strength=np.clip(np.log1p(count)*99.,0,255).reshape(s.shape[:2])
    return np.maximum(s,(strength[:,:,None]*np.array([.71,.91,1.])).astype('uint8'))
if __name__=='__main__':
    x,y,z=c.T
    ims=[]
    for z0,z1 in [(2.45,9.475),(9.475,23.417),(23.417,42),(42,79)]:
        q=(z>z0)&(z<z1)
        ims.append(diagram(None,(x[q],y[q]),(90,120),4.))
    cv2.imwrite('qa/coberta/plan.png',np.hstack(ims))
    for z0,z1 in [(1.987,4.21),(5.37,9.13),(9.411,15.617),(18.824,23.)]:
        m=(z>=z0)&(z<z1)&(np.abs(x)<20)&(y<-1.)
        t=cv2.GaussianBlur(np.histogram2d(x[m],y[m],bins=(90,160),range=[[-22.5,22.5],[-60.,20.]])[0],(0,0),1.45)
        w=np.argwhere((t==cv2.dilate(t,np.ones((9,9),'uint8')))&(t>1.))
        w=sorted([(round(t[i,j]),round(i*.5-22.25,1),round(j*.5-59.75,1)) for i,j in w],reverse=True)
        print(z0,' · ','  '.join('%0.1f,%0.1f'%(i,j) for a,i,j in w[:16]))

