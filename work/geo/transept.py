from vitri import *
from scipy.ndimage import gaussian_filter
x,y,z=xyz.T
for k,(a,b) in enumerate([(2.75,5.5),(5.52,11.836),(12,23.737),(23.75,37.821),(37.831,64.)]):
 v=(z>a)&(z<b)
 H,*_=np.histogram2d(y[v],abs(x[v]),range=[[-15,45],[0,37.5]],bins=(960,600))
 g=np.clip((gaussian_filter(H,.713)*2.)**.477,0.,1.)
 p=cv2.cvtColor((255*g[::-1]).astype('uint8'),cv2.COLOR_GRAY2BGR)
 for i in range(6):
    for j in range(-2,7):
        pt=(i*120,720-j*120)
        cv2.drawMarker(p,pt,(71,97,220),cv2.MARKER_CROSS,11)
        if i in (0,4):cv2.putText(p,str(j*7.5),(pt[0]+8,pt[1]+2),0,.41,(76,138,201))
        if j==2:cv2.putText(p,str(i*7.5),(pt[0]-5,pt[1]+24),0,.41,(201,138,76))
 cv2.imwrite('qa/interior/tr-'+str(k)+'.png',p)

