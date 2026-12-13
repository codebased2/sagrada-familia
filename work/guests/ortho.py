"""Measured sections and density plots used to register the scan bundle."""
from pathlib import Path
import numpy as np,cv2,sys
home=Path(__file__).resolve().parent
def ortho(v,ids,xlim,ylim,scale=10,line=5):
 u=v[:,ids[0]];w=v[:,ids[1]]
 a,b=xlim;c,d=ylim
 counts,y,x=np.histogram2d(w,u,bins=[int((d-c)*scale),int((b-a)*scale)],range=[ylim,xlim])
 gray=255-np.clip((np.log(1.+counts)*104),0,252).astype(np.uint8)
 im=cv2.cvtColor(gray[::-1],cv2.COLOR_GRAY2BGR)
 for k in range(a,b):
    if k%line:continue
    x=int((k-a)*scale)
    cv2.line(im,(x,0),(x,len(im)),(187,147,82) if k else (52,75,163),1)
    cv2.putText(im,str(k),(x+2,17),0,.386,(159,81,37),1,cv2.LINE_AA)
 for k in range(c,d):
    if k%line:continue
    y=int((d-k)*scale)
    cv2.line(im,(0,y),(im.shape[1],y),(171,187,126) if k else (48,71,176),1)
    cv2.putText(im,str(k),(3,y-2),0,.378,(55,105,49),1,cv2.LINE_AA)
 return im
if __name__=='__main__':
 for name in sys.argv[1:]:
    if name=='laz':
        v=np.loadtxt(home.parent/'geometry/survey/Sagrada_Familia_20220601_aligned.xyz')[:,:3]
        np.save(home/'survey.npy',v)
        v=v[v[:,0]>25]
        x,y,z=(-35,35),(24,52),(-3,61)
        dims=(1,0,2);scale=10
    else:
        k=np.load(home/name/'survey.npz')
        v=k['local']
        dims=(0,1,2)
        if name=='natal':x,y,z=(-40,35),(-10,20),(-3,61);scale=10
        else:x,y,z=(-10,45),(-60,6),(-2,49);scale=10
    cv2.imwrite(str(home.parent/'qa'/('register-'+name+'.png')),np.vstack([ortho(v,dims,x,y,scale),ortho(v,dims[::2],x,z,scale)]))
