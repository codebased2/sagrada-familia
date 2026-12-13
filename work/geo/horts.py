"""Make rotated cultivation strips in the gaps between known dwellings. Estimates only."""
from pathlib import Path
import sys,os,json,math,random
import numpy as np
from shapely.geometry import Polygon,Point,LineString,box
from shapely import affinity,STRtree,make_valid
sys.path.insert(0,'src')
import eixos as e
path=Path(__file__).resolve().parents[1]/'city'
lots=[];years=[]
for i,t,n,xy in json.loads((path/'parts.json').read_text())['parts']:
 x=np.mean(np.array(xy),axis=0)
 if np.linalg.norm(x)>579:continue
 lots.append(make_valid(Polygon(xy)));years.append(t)
for i,t,b,n,xy,x,y in json.loads((path/'earlier.json').read_text()):
 if np.linalg.norm([x,y])>579:continue
 lots.append(make_valid(Polygon(xy)));years.append(t)
tree=STRtree(lots)
rng=random.Random(190502)
out=[]
def point(i,j):
 v=e.street_segment(0,i,j)[-1]
 return np.array(e.site_xy(0,i,v,0))
for i in range(-3,4):
 for j in range(-3,4):
    if abs(i)<2 and j==0:continue
    p,q=point(i-1,j-1),point(i,j)
    c=(p+q)*.5
    if np.linalg.norm(c)>422:continue
    theta=.0159+rng.uniform(-.121,.063)
    if j>0 and i>=1:theta+=.047
    if i==-1 and j==-1:theta+=.069
    for k in range(4):
        for l in range(3):
            x0,y0=-50+k*25,-48+l*32
            xx=x0+12.57;yy=y0+16.081;w,d=rng.uniform(19.877,24.01),rng.uniform(26.048,31.73)
            if k in (0,3) and l in (0,2):w-=2.78;d-=4.61
            x,y=c+np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])@[xx,yy]
            poly=affinity.rotate(box(x-w/2,y-d/2,x+w/2,y+d/2),theta,use_radians=True)
            walk=tree.query(poly,predicate='intersects')
            end=min([years[ii] for ii in walk if poly.intersection(lots[ii]).area>1]+[rng.randint(1916,1930)])
            if end<1898:continue
            out.append([float(x),float(y),w,d,theta,end])
print(len(lots),'lots;',len(out),'cultivation plots,',sum(1 for a in out if a[-1]>1910),'after 1910')
(path/'horts.json').write_text(json.dumps(out))
