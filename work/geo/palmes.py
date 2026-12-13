"""Fit the cant, drop and azimuth of the seven-sided canopy.
Two independent cameras were previously fitted to a registered scan,
using the apse stained glass and ribs, not the object fitted here.
The picked points refer to the two diagnostic images in qa/interior/.
"""
from vitri import *
ref=[("175879189",(5883,3227),[2385,1900],[1110./635,1250./716]),("197452340",(4010,5346),[1415,3400],[1180./635,1290./694])]
poses=[np.load(q/(n+'-params.npy')) for n,_,_,_ in ref]
def preview(p,i):
    n,wh,off,scale=ref[i]
    return (project(poses[i],wh,np.array(p).reshape(-1,3))[:,:2]-off)/scale
# rim at the centre of its vertical parchment, not the copper frame on either side
edge=np.array([[(319,133),(466,164),(511,255),(396,309),(240,309),(121,255),(151,164)],
               [(299,90),(448,127),(505,244),(392,319),(208,319),(92,245),(127,126)]])
def geom(x):
    X,Y,Z,R,a,b,th=x
    plane=np.array([[np.cos(th),np.sin(th),0.],[-np.sin(th),np.cos(th),0.],[0,0,1.]])
    t=np.arange(7)*np.pi*2/7.
    points=R*np.column_stack((np.sin(t),-np.cos(t)*np.cos(b),np.cos(t)*np.sin(b)))
    points=(points@plane.T)+[X,Y,Z]
    points[:,2]+=a*points[:,0]
    return points
def residual(x):
    p=geom(x)
    return np.r_[(np.array([preview(p,j) for j in range(2)])-edge).ravel(),(x[3]-2.5)*100.,x[6]*40,x[4]*125,x[0]*26,(x[1]-15.)*15]
x0=np.array([0,15,9.83,2.5,0,.286,0])
r=least_squares(residual,x0,diff_step=.0001,loss='soft_l1',f_scale=10)
p=geom(r.x)
print('poses',*[v[:7].round(4) for v in poses])
print('fit',r.x.round(4))
print('corners',p.round(3))
for j in range(2):print('px',preview(p,j).round(1))
for n,coords,seed in [('top',[[318,316],[299,309]],[0,14.65,8.5]),('arms',[[318,351],[299,349]],[0,14.6,7.96]),('base',[[318,578],[299,583]],[0,14.6,6.05]),('wrist',[[259,346],[244,343]],[-.7,14.6,8]),('feet',[[320,508],[299,521]],[0,14.63,6.58]),('organ peak',[[141,534],[105,599]],[-3,31.,8.83])]:
    f=lambda t:(np.array([preview(t,k)[0]-coords[k] for k in range(2)])).reshape(-1)
    q0=least_squares(f,np.array(seed,float))
    print(n,q0.x.round(3),'err',np.round(np.sqrt(2*q0.cost),2))
np.save('qa/interior/rim.npy',r.x)

