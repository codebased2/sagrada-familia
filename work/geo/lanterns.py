"""Envelope and phase of the radial ribs from June 2022 ICGC laser returns.
Midpoint is registered to the crossing. Outliers include fall-arrest nets, crane and
a maintenance deck. Average radii below are for checking a model, not load estimates.
"""
import numpy as np
from scipy.optimize import least_squares
import csv
from pathlib import Path
base=Path(__file__).resolve().parents[1]
d=base/'geometry/survey'
P=np.loadtxt(d/'Sagrada_Familia_20220601_aligned.xyz')
Q=P[P[:,2]>37.];x,y,z=Q.T
def fit(k,j,a,b,n,r,h1,h2,tol,stag=.17):
    mask=(abs(np.hypot(x-a,y-b)-np.polyval(r,(z-80.)/20))<tol)&(z>=h1)&(z<h2)
    xyz=Q[mask];xx,yy,zz=xyz.T
    def least(p):
        dx,dy=xx-p[0],yy-p[1];theta=np.arctan2(dy,dx);t=(zz-80.)/20.
        return np.hypot(dx,dy)-np.polyval(p[2:-2],t)-p[-1]*np.cos(theta*n)-p[-2]*np.sin(theta*n)
    p=least_squares(least,[a,b,*r,0.,0.],loss='soft_l1',f_scale=stag).x
    sx,sy=p[:2];tilt=np.rad2deg(np.arctan2(p[-2],p[-1]))/n
    err=least(p)
    return [k,j,sx,sy,tilt,np.hypot(*p[-2:]),np.median(abs(err)),*[np.polyval(p[2:-2],(h-80.)/20.) for h in np.arange(h1,h2+1,5)]]
with (d/'lanterns.csv').open('w') as f:
 w=csv.writer(f)
 w.writerow(['key','first_z','x','y','radial_ridge_deg','rib_amp_m','abs_median','r(z0)','r(z0+5m) ... through last observation'])
 def go(line):
    line=line[:2]+list(np.round(line[2:],3))
    w.writerow(line)
    print(*line)
 go(fit('M',55,0,23.5,14,[-.362,-1.9,7.43],55,115,.93,.102))
 for k,a,b in [('L',11.25,11.25),('A',-11.25,-11.25),('K',-11.25,11.25),('J',11.25,-11.25)]:
    go(fit(k,55,a,b,8,[-.225,-.239,3.861],55,95,.582,.105))
 go(fit('C',75,0,0,12,[-1.14,9.88],75,95,.924))
 go(fit('C',85,0,0,12,[-1.14,9.88],85,105,.691))

