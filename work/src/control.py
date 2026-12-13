"""Triangulate the local source of a marksman's notes against the production geometry."""
import bpy,sys,os
from pathlib import Path
from mathutils import Vector as V
import math,numpy as np
scene=sys.argv[sys.argv.index('--')+1]
base=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(base/'3d'/(scene+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
def tight(o):
    vs=[o.matrix_world@V(i) for i in o.bound_box]
    return (tuple(round(min(v[i] for v in vs),2) for i in range(3)),tuple(round(max(v[i] for v in vs),2) for i in range(3)))
def coords(v):return tuple(round(c,3)for c in v)
def probe(frame,positions,width=1440):
    s.frame_set(frame)
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    cam=s.camera.evaluated_get(dg);C=cam.matrix_world;lens=cam.data.lens
    print('CAM',frame,lens,coords(C.translation),flush=True)
    rays=[C.to_3x3()@V(((x/width-.5)*36.,(.28125-y/width)*36.,-lens)).normalized() for x,y in positions]
    best=[(maxd:=148,None,None,None) for _ in positions]
    directions=np.asarray(rays,'f');inv=1./(directions+1.e-12)
    for inst in dg.object_instances:
        ob=inst.object
        if ob.type!='MESH' or not ob.visible_camera or ob.hide_render or not inst.show_self or not len(ob.data.vertices):continue
        M=inst.matrix_world
        b=np.asarray([M@V(i)-C.translation for i in ob.bound_box])
        lo=b.min(axis=0);hi=b.max(axis=0)
        if min(lo)>maxd or max(hi)<-maxd:continue
        u,v=lo*inv,hi*inv
        hits=np.where(np.maximum(0,np.minimum(u,v).max(axis=1))<np.minimum(maxd,np.maximum(u,v).min(axis=1))+.001)[0]
        if not hits.size:continue
        w=M.inverted_safe()
        start=w@C.translation
        for i in hits:
            hit,point,normal,face=ob.ray_cast(start,w.to_3x3()@rays[i])
            if not hit:continue
            pt=M@point
            dist=(pt-C.translation).length
            if dist<best[i][0]:best[i]=(dist,ob.name,pt,face)
    ids={}
    for (x,y),(d,key,pt,face) in zip(positions,best):
        if not key:continue
        if key not in ids:
            ob=bpy.data.objects[key]
            ids[key]=len(ids)
            print('OBJ',frame,ids[key],key,len(ob.data.polygons),tight(ob),flush=True)
        print('HIT',x,y,ids[key],coords(pt),face,flush=True)
if 'Passio' in scene:
    probe(631,[(x,y)for x in range(1950,2360,80)for y in range(1130,1451,20)],3840)
else:
    probe(772,[(x,y)for y in range(56,90,3)for x in range(516,558,4)])
    probe(815,[(x,y)for y in range(660,718,5)for x in range(530,593,4)])
    probe(841,[(x,y)for y in range(280,483,13)for x in range(606,833,17)])

