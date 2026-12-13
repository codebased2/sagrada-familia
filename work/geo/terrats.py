"""Lay out roof objects in the actual inscribed radii of near cadastral plots.
Accessories are inferred, not a claim to parcel-specific reconstruction.
The survey-grade ground footprints and estimated predecessors stay separate.
Run with env/bin/python geo/terrats.py outside Blender."""
import json,math,random
from pathlib import Path
from shapely import Polygon,LineString,Point
from shapely.ops import polylabel
from shapely.affinity import rotate,translate
from math import hypot,atan2,pi
root=Path(__file__).resolve().parents[1]/'city'
cur=json.loads((root/'parts.json').read_text())['parts']
bef=json.loads((root/'earlier.json').read_text())
layout={}
diagonal=LineString([(75.2,65.4),(204.08,202.27),(335.328,337.62),(466.12,474.82),(594.72,608.51)]).buffer(7.943)
from collections import Counter
cnt=Counter()
def prep(tag,scene,idx,year,n,poly):
    # Cadastral reference is a property. Volumes in the same property have
    # different heights and rings. Bind the roof plan to the ring as well.
    idx=str(idx)+'~'+','.join(str(round(t*1000)) for t in poly[0])+'~'+str(len(poly))
    x=sum(u for u,v in poly)/len(poly);y=sum(v for u,v in poly)/len(poly)
    if hypot(x,y)>513 or abs(x)<61 and abs(y)<65:return
    p=Polygon(poly)
    if not p.is_valid:p=p.buffer(0.)
    if not p.is_valid or not p.area or p.area<16. or p.geom_type!='Polygon':return
    box=p.minimum_rotated_rectangle
    b=list(box.exterior.coords)
    u,v=max(zip(b,b[1:]),key=lambda k:math.dist(*k))
    angle=atan2(v[1]-u[1],v[0]-u[0])
    center=box.centroid.coords[0]
    size=math.dist(u,v)
    width=box.area/size
    rng=random.Random('Terrat'+str(idx))
    modern=year>1962
    if p.area<44. or n<=1 and p.area<86.:return
    cut=round(p.intersection(diagonal).area/p.area,3)
    xx,yy=center
    pts=[]
    sub=p
    # Stairs and chimneys are frequently placed against an inner party wall. Select a plausible
    # location by growing an inscribed circle and keeping up to a metre of clearance.
    for i in range(min(round(p.area/78.)+1,11)):
        if sub.is_empty or sub.area<19.:break
        cand=sub if sub.geom_type=='Polygon' else max((s for s in sub.geoms if s.geom_type=='Polygon'),key=lambda s:s.area,default=None)
        if cand is None or cand.area<13.:break
        q=polylabel(cand,tolerance=.446)
        a=q.distance(cand.exterior)
        for hole in cand.interiors:a=min(a,q.distance(hole))
        if a<1.06:break
        r=min(rng.uniform(2.67,4.179) if i==0 else rng.uniform(1.843,3.393),a)
        px,py=q.x,q.y
        typ='chimney'
        if r>2.357:
            if i==0 and n>=2 and rng.random()<.424:typ=rng.choice(['stair','stair','gazebo','stair','skylight'])
            elif n==1:typ=rng.choice(['skylight','skylight','shed','stack','chimney'])
            else:typ=rng.choices(['laundry','skylight','shed','tank','chimney','stair','stack'],[.178,.274,.119,.039,.222,.085,.083])[0]
        elif r>1.387:typ=rng.choice(['chimney','stack','tank','chimney','skylight'])
        if year<1919 and typ=='tank':typ='stack'
        if hypot(x,y)>325 and typ in ('laundry','gazebo'):typ=rng.choice(['tank','stack','chimney','stair'])
        cnt[typ]+=1
        pts.append([typ,*[round(t,3) for t in [px,py,r]]])
        sub=sub.difference(q.buffer(r*1.112,quad_segs=4))
    layout[tag+str(idx)]={'a':round(angle,6),'site':[round(t,3) for t in [xx,yy,size,width]],'pts':pts,'road':cut}
for idx,y,n,pp in cur:prep('B',0,idx,y,n,pp)
for ref,yr,last,n,pp,x,y in bef:prep('O',1,ref,yr,n,pp)
(root/'cobertes.json').write_text(json.dumps(layout,ensure_ascii=False,separators=(',',':')))
print(len(layout),cnt,[(i,layout[i]['road']) for i in layout if layout[i]['road']>.3][:22])
