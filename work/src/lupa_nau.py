"""Measure supports and handover points in actual local metres."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('NausT')
from common import *
import re
sc.frame_set(810)
def box(o):
 xyz=np.asarray(o.bound_box);p=np.asarray(o.matrix_world)
 points=xyz@p[:3,:3].T+p[:3,3]
 return np.array([points.min(0),points.max(0)])
for o in list(sc.objects):
 if o.type!='MESH' or not o.animation_data or not o.animation_data.action:continue
 c=next((c for c in channels(o) if c.data_path=='hide_render'),None)
 if not c:continue
 shifts=sorted((round(k.co.x,2),k.co.y)for k in c.keyframe_points)
 a=next((t for t,v in shifts if v<.5),1)
 b=next((t for t,v in shifts if t>a and v>.5),None) or 2000
 if b<795 or a>844:continue
 lo,hi=box(o);size=hi-lo
 j=sum(len(c.keyframe_points) for c in channels(o) if c.data_path=='location')
 if (807<=a<=813 or j>9 and a<=809<b and hi[2]>39 or (a>780 and 842<=b<=849 and hi[2]>24 and max(size)>5)) and max(size)>2.:
    print('ITEM',o.name,a,b,'m',','.join(str(round(float(x),2))for x in np.r_[lo,hi]),'faces',len(o.data.polygons),'motion',j)
print('lens',sc.camera.name)
for f in [798,806,810,815,818,836,843]:
 sc.frame_set(f)
 print('LOC',f,np.asarray(sc.camera.matrix_world)[:3,3],np.asarray(sc.camera.matrix_world)[:3,2]*-1)
 if f==810:
    for o in sc.objects:
        if o.type=='MESH' and not o.hide_render and o.matrix_world.translation.z>43 and abs(o.matrix_world.translation.x)<55 and abs(o.matrix_world.translation.y)<55:print('CARRY',o.name,tuple(round(x,2)for x in o.matrix_world.translation))
