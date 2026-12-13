"""Estimate where the earlier one and two-storey fabric lay beneath postwar replacements.
The period orthophotographs indicate occupied plots but do not specify building heights."""
import os,json,math,random,numpy as np,cv2,collections
from pathlib import Path
from shapely.geometry import Polygon,Point
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
base=Path(__file__).resolve().parents[1]/'city'
cadastral=json.loads((base/'parts.json').read_text())
image=cv2.imread(str(base/'blanc_i_negre_1945-1946_800.jpg'),0)
a=np.array(cadastral['basis'])
origin=np.array(cadastral['origin'])-np.array([430987,4583894])
group=collections.defaultdict(list)
def local(xy):return ((np.asarray(xy)@a.T+origin)*[1,-1]+800).astype('int32')
for id_,year,n,xy in cadastral['parts']:
    if year<=1919:continue
    if math.hypot(*xy[0])>945:continue
    p=Polygon(xy)
    if p.area<16:continue
    if not p.is_valid:p=p.buffer(0)
    group[id_,year].append(p)
rows=[]
for (ref,year),pieces in group.items():
    rng=random.Random(ref+'1970')
    joined=unary_union(pieces)
    basis=list(joined.geoms) if hasattr(joined,'geoms') else [joined]
    for ob in basis:
        if ob.area<74:continue
        ob=ob.simplify(.75).buffer(-.087,join_style=2)
        if ob.is_empty or ob.geom_type!='Polygon':continue
        x,y=ob.representative_point().coords[0]
        if abs(x)<74 and abs(y+8)<74:continue
        if abs(abs(x)-133)<56 and abs(y+8)<57:continue
        xy=orient(ob,sign=1.).exterior.coords[:-1]
        px,py=local([[x,y]])[0]
        if not (15<=px<1585 and 15<=py<1585):
            if rng.random()<.41:continue
            std=44.
        else:
            check=image[py-8:py+8,px-8:px+8]
            std=check.std()
            if std<22 or check.mean()<=33:continue
        # Preserve the earlier open spaces longest near the former boundaries of the city.
        if rng.random()<.23 or (year<1933 and rng.random()<.71):continue
        r=math.hypot(x,y)
        if x>131 and y>-107:adj=5
        elif x<-100 or y<-168:adj=-6
        else:adj=0
        begin=round(1919+rng.gauss(0,8.2)+adj+(5 if r<173 else 0))
        begin=max(1891,min(1945,begin))
        if begin>=year-1:continue
        n=rng.choices([1,2,3,4,5,6],[24,34,21,11,7,3])[0]
        if ob.area>561:n=rng.choice([1,2,2,3])
        if std>64 and ob.area<292:n=min(6,n+1)
        x0,y0,x1,y1=ob.bounds
        if x1-x0>70 or y1-y0>70:continue
        if x>66 and abs(y+8)<65 and r<160:n=min(n,3)
        rows.append((ref,begin,year,n,[[round(xx,3),round(yy,3)] for xx,yy in xy],round(float(x),3),round(float(y),3)))
(base/'earlier.json').write_text(json.dumps(rows,separators=(',',':')))
print('Estimated predecessor footprints',len(rows))
print({k:sum(l[1]<=k<l[2] for l in rows) for k in [1905,1915,1925,1930,1945,1954,1968,1977]})

