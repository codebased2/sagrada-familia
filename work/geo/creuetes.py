"""Plan of the side aisles in five horizontal slices, from registered mesh."""
from vitri import *
from scipy.ndimage import gaussian_filter
x,y,z=xyz.T
arr=[]
for k,(a,b) in enumerate([(.05,1.55),(1.585,3.315),(3.315,7.755),(7.755,12.445),(12.445,15.5)]):
 v=(z>a)&(z<b)
 H,*_=np.histogram2d(abs(x[v]),y[v],range=[[15.,25.],[-56.25,-11.25]],bins=(240,1080))
 g=np.clip((gaussian_filter(H,.867)*2.3)**.486,0.,1.)
 p=cv2.cvtColor((255*g[::-1]).astype('uint8'),cv2.COLOR_GRAY2BGR)
 for i in range(6):
    for j in (0,1,2,3,4):
        pt=(90+i*180,240-j*60)
        cv2.drawMarker(p,pt,(53,129,220),cv2.MARKER_CROSS,11)
        if j==3:cv2.putText(p,str(-52.5+i*7.5),(pt[0]+8,pt[1]-6),0,.45,(90,138,200))
        if i==0:cv2.putText(p,str(15+j*2.5),(pt[0]-59,pt[1]+12),0,.46,(208,143,119))
 arr.append(p)
cv2.imwrite('qa/interior/passatge.png',np.vstack(arr))
