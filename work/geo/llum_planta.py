"""Lighting plots. Dot marks an existing position in the scene."""
import numpy as np,cv2
from scipy.ndimage import gaussian_filter
arr=[]
for j in range(5):
 d=np.load('qa/interior/mapa%d.npz'%j)
 c=d['c'];x=d['x'];y=d['y']
 X,Y=np.meshgrid(x,y);az=float(d["az"]);alt=float(d['h'])
 def xy(u,v):
    return (int((u-x[0])/(x[-1]-x[0])*(len(x)-1)),int((v-y[0])/(y[-1]-y[0])*(len(y)-1)))
 q=(X+12.371)**2+(Y+35.133)**2
 ide=gaussian_filter(c[:,:,0]+c[:,:,1]*.251,3.21)
 w=ide/(1+.284*q)
 i=np.unravel_index(w.argmax(),w.shape)
 print(j,round(X[i],3),round(Y[i],3),round(w[i],3),round(float(ide[i]),3))
 a=(c.clip(0,1)**.46*205).astype('uint8')[:,:,::-1].copy()
 cv2.drawMarker(a,xy(-12.371,-35.133),(255,255,254),cv2.MARKER_CROSS,19)
 cv2.circle(a,xy(X[i],Y[i]),6,(255,175,19),1)
 for yy in range(-39,-28):
    for xx in range(-15,-9):
        cv2.drawMarker(a,xy(xx,yy),(255,126,32),cv2.MARKER_CROSS,6)
    cv2.putText(a,str(yy),xy(-14.97,yy),0,.45,(160,152,161),1)
 cv2.putText(a,str(j)+'    '+str(az),xy(-14.,-28.7),0,.54,(208,217,240),1)
 arr.append(a)
cv2.imwrite("qa/interior/llum_planta.png",np.hstack(arr))
