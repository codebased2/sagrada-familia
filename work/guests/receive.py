"""Fit a receiver next to the near post of the crypt gantry.
The toes stay on the ground. The hands settle outside the stone lobes."""
from handle import *
import os
def cup0():
 t=np.array([403,402,397,394,390,384,381,378,373,368,366,366,365,363,362,361,360,360,359,357,355,353,351,350,349,351,353,357,364,371,381,387])
 n=np.arange(len(t));one=np.ones(len(t))
 pts={}
 for sx,sign in [('l',1.),('r',-1.)]:
    x0=np.interp(n,[0,7,11,16,19,23,26,31],[.186,.171,.168,.145,.131,.134,.168,.181])
    z0=np.interp(n,[0,5,10,14,16,18,19,21,23,26,28,31],[.522,.617,.712,.758,.815,.853,.798,.696,.669,.612,.56,.539])
    y0=np.interp(n,[0,6,11,15,18,19,21,22,25,28,31],[-.142,-.197,-.233,-.241,-.247,-.257,-.269,-.267,-.248,-.193,-.132])
    # For the last 2–3 frames the palm runs immediately alongside the moulded surface.
    y0+=np.interp(n,[0,11,17,21,22,24,31],[0,0,-.018,-.006,-.004,.012,.0])*(1 if sx=='l' else -.23)
    pts[sx]=np.stack([sign*x0,y0,z0],1)
 constrained('carpenter-character','26_11',t,pts,'creceive',False)
def test():
 a=np.load(output/'creceive.npz')
 H=1.741;ang=-1.524
 rot=np.array([[np.cos(ang),np.sin(ang),0],[-np.sin(ang),np.cos(ang),0],[0,0,1]])
 rock=np.load('surf/dovella.npz')['v']
 from scipy.spatial import cKDTree
 tree=cKDTree(rock)
 for n in range(79,96):
    def interp(k):
        t=(n-72)*31/26;i=int(t);u=t-i
        return (a[k][i]*(1-u)+a[k][i+1]*u)@rot*H+np.array([1.359,.052,.003])
    head=interp('head');hand=interp('lhand');right=interp('rhand')
    m=interp('co')
    tau=np.clip((n-75)/10.,0.,1.)
    lift=np.interp(n-89,[-26,-20,-17,-12,-9,-6,-4,-2,-1,0],[-.666,-.647,-.249,1.154,1.723,1.638,1.047,.387,.127,.001])
    z=.869+lift
    p=np.array([0,-2.511*(1-tau*tau*(3-2*tau)),z])
    xyz=m-p
    r=np.sqrt(xyz[:,0]**2+xyz[:,1]**2)
    inside=(xyz[:,2]>.002)&(xyz[:,2]<.46)&(r<.68)
    idx=((xyz[:,2]>-.054)&(xyz[:,2]<.516))
    print(n,'XYZ',np.round(head,2),hand.round(2),right.round(2),'stone',p.round(2),'dist_h_l_r',np.round(tree.query(np.asarray([head,hand,right])-p)[0],3),'inside',inside.sum(),'rmin',round(r[idx].min(initial=2),3),'min',round(tree.query(xyz)[0].min(),3))
if __name__=='__main__':
 adjust();cup0();test()

