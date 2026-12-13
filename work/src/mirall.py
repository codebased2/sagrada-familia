"""Intersect camera paths with the illuminated pond and its auxiliary lights."""
import bpy,sys
from pathlib import Path
from mathutils import Vector as V
import math
scene,frame,w,coords=sys.argv[sys.argv.index('--')+1:][:4]
p=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(p/'3d'/(scene+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene;s.frame_set(int(frame));deps=bpy.context.evaluated_depsgraph_get()
cam=s.camera.matrix_world
print('eye',tuple(cam.translation))
lights=[]
for ob in s.objects:
 if ob.type!='LIGHT' or ob.hide_render or not ob.visible_glossy:continue
 d=ob.data
 if d.type=='SUN':continue
 r=d.size*.5 if d.type=='AREA' else d.shadow_soft_size
 if r>.667 and d.energy>.0:
    lights.append([ob.name,r,ob.matrix_world.translation,d.energy,d.type,ob.matrix_world.to_quaternion()@V((0,0,-1))])
for n,r,x,e,t,a in sorted(lights,key=lambda obj:-obj[1])[:60]:
    print('light',n,'%.2f'%r,tuple(round(h,1) for h in x),'%.1f'%e,t)
width=int(w);height=round(width*.5625)
for loc in coords.split(','):
    u,v=map(float,loc.split('/'))
    x=(u+.5-width*.5)*36./width
    y=-(v+.5-height*.5)*36./width
    dr=cam.to_quaternion()@V((x,y,-s.camera.data.lens)).normalized()
    ray=s.ray_cast(deps,cam.translation,dr,distance=8000)
    if not ray[0]:continue
    print(loc,ray[4].name,tuple(round(h,1) for h in ray[1]))
    for normal in [ray[2],V((0.,0.,1.))]:
        ref=dr.reflect(normal)
        base=ray[1]+ref*.003
        candidates=[]
        for n,r,p,e,t,a in lights:
            q=p-base
            if q.dot(ref)<0:continue
            if t=='AREA':
                if a.dot(ref)>-.01:continue
                dis=q.dot(a)/a.dot(ref)
                d=(q-ref*dis).length
            else:d=(q-ref*q.dot(ref)).length
            if d<1.3*r:candidates.append((round(d/r,2),n))
        rx=s.ray_cast(deps,base,ref,distance=1900)
        hit=(rx[4].name,tuple(round(h,1) for h in rx[1])) if rx[0] else '-'
        print('   ',sorted(candidates)[:6],hit,flush=True)
