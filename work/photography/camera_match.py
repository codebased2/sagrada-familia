"""Approximate camera fit for the July 2020 aerial from a nominal Barcelona street grid."""
from scipy.optimize import least_squares
import numpy as np
from math import cos,sin,radians
D=400/3
F=1740*42/36
C=np.array([580,870])
control=[
 # Survey-free estimates of intersection centers. Uncertain points get lower weights.
 (-.5,.5,298,908,1.0),
 (-.5,-.5,766,1064,1.0),
 (.5,-.5,987,762,.9),
 (-1.5,-.5,466,1453,.9),
 (1.5,-.5,1141,540,.34),
 (1.5,.5,763,445,.23),
 (-.5,1.5,-61,792,.1),
]
points=np.array([[x*D,y*D,0] for x,y,*_ in control])
projected=np.array([[u,v] for _,_,u,v,_ in control])
weight=np.array([w for *_,w in control])
start=[26,37,0,500,15,-11,F]
def camera(theta,tilt,roll,d,dx,dy,f):
    theta,tilt,roll=map(radians,(theta,tilt,roll))
    az=np.array([cos(theta),sin(theta),0])
    up=np.array([0,0,1])
    front=az*cos(tilt)-up*sin(tilt)
    right=np.cross(az,up)
    right=right*cos(roll)+np.cross(right,front)*sin(roll)
    up=np.cross(right,front)
    R=np.array([right,-up,front])
    target=np.array([dx,dy,0]);origin=target-front*d
    return R,origin,target,f
def frame(param,pts):
    R,O,T,f=camera(*param)
    q=(np.array(pts)-O)@R.T
    return q[...,:2]*f/q[...,2:]+C
# Endpoints on crane masts and selected tower axes, traced on an analytical crop.
line_pairs=np.array([[[512,132],[496,362]],[[918,374],[865,803]],[[366,531],[331,914]],[[418,482],[387,863]],[[515,505],[482,889]],[[560,590],[524,953]],[[768,419],[729,738]]],float)
line_pairs=(line_pairs*1720/1020+[980,800])*1740/5250
def orientation_error(param):
    R,O,T,f=camera(*param)
    vanishing=C+f*R[:2,2]/R[2,2]
    projected=line_pairs[:,1]-vanishing
    slope=projected[:,0]/projected[:,1]
    err=(line_pairs[:,0,0]-line_pairs[:,1,0])-slope*(line_pairs[:,0,1]-line_pairs[:,1,1])
    return err
def fit():
    def residual(param):
        xy=frame(param,points)
        return np.r_[((xy-projected)*weight[:,None]).ravel(),(param[-1]-F)*.04,orientation_error(param)]
    res=least_squares(residual,start)
    print('Camera azimuth from +X, downward angle, roll, distance, target X, target Y, projected focal pixels',res.x)
    print(camera(*res.x))
    pred=frame(res.x,points)
    for o,p in zip(control,pred):print(o,np.round(p,2))
    print('residual',np.round(res.fun,2))
    for z in [0,25,90]:
        print(z,'corner projections')
        a=56.6666667;b=a-14.14
        for x,y in [(-a,b),(-a,-b),(-b,-a),(b,-a),(a,-b),(a,b),(b,a),(-b,a)]:
            uv=frame(res.x,[x,y,z])
            print((round(x,1),round(y,1)),np.round(uv,1))
    return res.x
if __name__=='__main__':fit()
