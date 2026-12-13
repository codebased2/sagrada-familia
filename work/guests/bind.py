"""Anatomical rig fitting diagnostics. Lengths shown in 100ths of stature."""
from motion import *
import cv2
D=here.parents[1]/'cast'/'mesh'
def body(name):
 a=np.load(D/(name+'.npz'))
 v=a['v']
 return v/v[:,2].max(),a['f']
def views(names,label='bind',scale=362):
 W=int(scale*.512);H=int(scale*1.10)
 im=np.full((H*len(names),W*3,3),243,np.uint8)
 for i,name in enumerate(names):
    v,f=body(name)
    print(name)
    for j in range(3):
        a=im[i*H:(i+1)*H,W*j:W*(j+1)]
        x,y,z=v.T
        if j==0:u=x;c=y;depth=(y-.005)*3.
        if j==1:u=y;c=x;depth=(x+.14)*2.
        if j==2:u=y;c=-x;depth=(-x+.14)*2.
        tx=(W*.5+u*scale).astype('i');ty=(1.012*scale-z*scale).astype('i')
        mask=(tx>=0)&(tx<W)&(ty>=0)&(ty<H)
        dark=np.clip(90+depth*314,0,237).astype('B')
        k=np.flatnonzero(mask);k=k[np.argsort(-depth[k])]
        a[ty[k],tx[k]]=dark[k,None]
        for n in range(-2,3):
            t=int(scale*n*.1+W*.5)
            a[:,t,2]=186 if n!=0 else 222
        for n in range(11):
            y=int(scale*(1.012-.1*n))
            a[y,:,0]=233
            cv2.putText(a,str(n*10),(2,y-3),cv2.FONT_HERSHEY_SIMPLEX,.287,(76,84,107),1,cv2.LINE_AA)
        cv2.putText(a,(name if j==0 else ('-X' if j==1 else '+X')),(1,H-9),cv2.FONT_HERSHEY_SIMPLEX,.37,(46,55,59),1,cv2.LINE_AA)
 cv2.imwrite(str(here.parents[1]/'qa'/(label+'.png')),im)
if __name__=='__main__':views(sys.argv[1:])
