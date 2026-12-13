from vitri import *
from scipy.ndimage import gaussian_filter
import cv2
for tag,low,high in [('corr',2.861,6.271),('short',6.272,18.096),('cases',18.11,26.94)]:
 x,y,z=xyz.T
 q=(abs(x)<22)&(y>5)&(y<49)&(z>low)&(z<high)
 k,*_=np.histogram2d(y[q],x[q],range=[[5,49],[-22,22]],bins=704)
 p=(255*np.clip((gaussian_filter(k,.89)*1.71)**.431,0.,1.)).astype('uint8')
 p=cv2.cvtColor(p[::-1,:],cv2.COLOR_GRAY2BGR)
 for x in range(-20,21,5):
    for y in range(5,49,5):
        a,b=(round((x+22)*16),round((49-y)*16))
        cv2.drawMarker(p,(a,b),(51,165,222),markerType=cv2.MARKER_CROSS,markerSize=7)
        if x==-20:cv2.putText(p,str(y),(2,b-4),0,.43,(31,81,239))
        if y==5:cv2.putText(p,str(x),(a-6,b+11),0,.43,(231,132,25))
 cv2.imwrite('qa/interior/walk-'+tag+'.png',p)

