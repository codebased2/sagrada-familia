"""Least-squares registration of June 2026 footage. Hand measurements at 1128 px width."""
import numpy as np
from scipy.optimize import least_squares
u=np.array([
# 3D landmark, measured image coordinate and uncertainty
[33.52,-14.91,98.45,533,155,8.],
[33.53,-7.50,107.08,558,127,15.],
[33.53,7.50,107.08,609,128,15.],
[33.52,14.95,98.45,636,163,9.],
[36.71,.0,55.261,587,277,14.],
[37.94,.0,4.2,590,512,16.],
[.04,-.015,165.19,576,83,22.],
[.04,-24.48,144.1,498,162,16.],
[22.77,-48.75,12.94,368,461,9],
[22.77,-41.25,12.94,401,463,9],
[22.77,-33.75,12.94,434,465,9],
[22.77,-48.75,25.,377,415,12],
[22.77,-41.25,25.,409,415,12],
[22.77,-33.75,25.,440,415,12],
[8.22,-48.75,50.5,408,310,14],
[8.22,-41.25,50.5,435,313,14],
[8.22,-33.75,50.5,461,316,14],
[8.22,-26.25,50.5,486,319,14]])
p=u[:,:3]
def projection(pos):
    x,y,z,az,elev,l,roll,k1=pos
    a,b,c=np.radians([az,elev,roll]);C=np.cos;S=np.sin
    view=np.array([-C(a)*C(b),S(a)*C(b),S(b)])
    horiz=np.array([S(a),C(a),0.])
    vert=np.cross(horiz,view)
    ax=np.stack([horiz*C(c)+vert*S(c),horiz*S(c)-vert*C(c),view])
    q=(p-pos[:3])@ax.T
    q[:,:2]/=q[:,2:3]
    r=(q[:,:2]**2).sum(1)
    return q[:,:2]*(l*1128/36)*(1.+k1*r[:,None])+[564.,317.25]
def loss(pos):
    return np.r_[((projection(pos)-u[:,3:5])/u[:,5:6]).ravel(),[(pos[2]-.646)/.926,pos[6]/1.513,pos[7]/.093]]
if __name__=='__main__':
 for klimit in [.000001,.24]:
    sol=least_squares(loss,[137.,-13.,.72,1.0,19.56,14.527,.0,.0],bounds=([84.,-52.,-1.,-21.,9.,7.14,-6.,-klimit],[177.,52.,11.,31.,43.,41.,6.,klimit]),loss='soft_l1',f_scale=1.26)
    print(sol.cost,np.round(sol.x,4),np.round(projection(sol.x),1).T)

