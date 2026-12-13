import numpy as np
from scipy.optimize import least_squares
import math,json,sys
from pathlib import Path
CROP=np.array([115,93]); WH=np.array([766.,1024.])
LM=[
(-36.11,14.98,100.084,449,249,1.25),(-35.45,7.5,110.144,489,240,1.25),(-35.45,-7.5,110.144,569,278,1.25),(-36.11,-14.98,100.084,615,328,1.25),
(.121,23.555,134.625,351,300,1.25),
(-47.18,0,43.44,596,513,.72),
(-48.32,0,38.60,605,559,.83),(-49.24,0,26.37,640,671,.84),
(-45.0,19.686,23.10,391,684,.55),(-43.91,21.74,13.9,344,807,.58),
(-45.,-19.686,23.1,789,770,.25),
(-41,0,6.9,626,981,.5),(-41,11.377,6.5,474,971,.5),
(-40.89,19.914,10.79,310,864,.13),(-40.89,25.601,10.79,236,856,.13),(-40.89,31.288,10.79,156,851,.13)]
def axes(p):
 yaw,pitch,roll=np.radians(p[3:6]);cy,sy=np.cos(yaw),np.sin(yaw);cp,sp=np.cos(pitch),np.sin(pitch);cr,sr=np.cos(roll),np.sin(roll)
 z=np.array([cy*cp,sy*cp,sp])
 x=np.array([sy,-cy,0.])
 y=np.cross(x,z)
 return np.array([x*cr+y*sr,y*cr-x*sr,-z]).T
def project(p,P):
 xyz=(np.array(P)-p[:3])@axes(p)
 return xyz[...,:2]/-xyz[...,2:3]*[p[6],-p[6]]+np.array(p[7:9])+WH/2+CROP
def solve(LM=LM,k=0):
 pts=np.array(LM)
 def err(p):
  r=project(p,pts[:,:3])-pts[:,3:5]
  return np.r_[(r*pts[:,5:6]).ravel(),(p[2]-1.45)*6,p[7:9]*(.175 if k==0 else .02)]
 p=least_squares(err,[-85,25,1.5,-23.,32.,-0.5,660.,0,0],bounds=([-125,1,.2,-49,12,-13,310,-120,-150],[-55,52,4.,-3,61,13,1270,120,150])).x
 print(k,p.round(3))
 proj=project(p,pts[:,:3])
 print('  prev     ideal    diff')
 print(np.c_[proj,pts[:,3:5],proj-pts[:,3:5]].round().astype(int))
 return p
def output(p,n):
 data={'cam':p.tolist(),'basis':axes(p).tolist(),'w':int(WH[0]),'h':int(WH[1])}
 Path('qa/angle/'+n+'.json').write_text(json.dumps(data,indent=1))
if __name__=='__main__':
 output(solve(),'cam'); output(solve(k=1),'camB')

