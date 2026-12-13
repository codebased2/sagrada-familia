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
    s.frame_set(int(frame),subframe=frame-int(frame))
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    cam=s.camera.evaluated_get(dg);C=cam.matrix_world;lens=cam.data.lens
    print('CAM',frame,lens,coords(C.translation),flush=True)
    rays=[C.to_3x3()@V(((x/width-.5)*36.,(.28125-y/width)*36.,-lens)).normalized() for x,y in positions]
    best=[(maxd:=9000,None,None,None) for _ in positions]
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
        print('HIT',x,y,ids[key],coords(pt),face,bpy.data.objects[key].data.materials[bpy.data.objects[key].data.polygons[face].material_index].name,flush=True)

for k,ids in ([('DC02',[47,81])] if scene.startswith('02') else [('DA03',[124])]):
    import json,collections
    f=json.load(open(base/'farm'/(k+'.json')))
    for i in ids:
        loc=[(x,y)for x in range(711,939,29)for y in range(67,147,9)]+[(50,y) for y in range(25,177,7)] if k=='DA03' else [(x,y)for x in range(571,673,6)for y in range(81,111,3)] if i==81 else [(x,y) for x in range(320,580,35)for y in range(175,300,9)]
        probe(f[str(i)][0],loc,1064 if k=='DA03' else 992 if i==81 else 890)
    print('GARDEN',[(o.name,len(o.data.polygons)) for o in s.objects if o.name.startswith('Feixes de Sant')])
    print('MESH',collections.Counter(o.name.split('.')[0] for o in s.objects if 'thrust' in o.name or 'Roof' in o.name or 'volta' in o.name))
