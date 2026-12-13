import os,sys,bpy,numpy as np
from mathutils import Vector as V
from pathlib import Path
argv=sys.argv[sys.argv.index('--')+1:]
where=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(where/'3d'/(argv[0]+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene;s.frame_set(int(argv[1]))
bpy.context.view_layer.update()
camera=s.camera
v=camera.data.view_frame(scene=s)
print('camera',camera.name,list(map(tuple,v)))
M=camera.matrix_world
g=bpy.context.evaluated_depsgraph_get()
for pair in argv[2:]:
 u,w=map(float,pair.split(','))
 target=M@(v[2].lerp(v[1],u).lerp(v[3].lerp(v[0],u),1.-w))
 origin=M.translation;d=(target-origin).normalized()
 print('RAY',u,w)
 for j in range(6):
    result,location,normal,index,ob,transform=s.ray_cast(g,origin,d)
    if not result:break
    if ob.hide_render: print('hide',ob.name)
    else:
        props=[ob.data.materials[ob.data.polygons[index].material_index].name] if ob.type=='MESH' and len(ob.data.polygons)>index>=0 and ob.data.materials else []
        print(ob.name,props,index,tuple(round(t,3) for t in location),tuple(round(t,2) for t in normal),round(d.dot(normal),3))
    origin=location+d*.0013

