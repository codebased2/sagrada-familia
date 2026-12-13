"""Accelerate the final chantier clearance, leaving the sky, street and camera on their clocks."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('RamblesQ')
from common import *
from stage import save
pts=[(1360.,1360.),(1363.,1361.97),(1366.,1363.48),(1368.,1364.187),(1371,1364.95),(1379.,1366.631),(1380.,1367.1),(1384,1384)]
def earlier(t):
    for (x,a),(y,b) in zip(pts,pts[1:]):
        if x<=t<=y:return a+(b-a)*((t-x)/(y-x))
    return t
seen=set()
for o in list(sc.objects):
    if o.type not in ('MESH','EMPTY') or not o.animation_data:continue
    if not any(c.name.startswith(('06   Construcció','23   Grua central',' Corretges i accessos','01   ','12   Aplec i maniobres','04   Portes i vitralls')) for c in o.users_collection):continue
    for c in channels(o):
        if c.as_pointer() in seen or not len(c.keyframe_points) or c.range()[1]<=1360:continue
        if c.range()[1]>1383 and not any(1360<p.co.x<1384 for p in c.keyframe_points):continue
        seen.add(c.as_pointer())
        coords=[tuple(p.co) for p in c.keyframe_points]
        for p,(t,y) in zip(c.keyframe_points,coords):
            if 1360<t<1384:p.co_ui=(earlier(t),y)
        c.update()
print('Reblocked',len(seen),'channels')
assert len(seen)>80
save('RamblesU',1370)
