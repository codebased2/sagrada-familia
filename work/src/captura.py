"""Angular depth checks against the actual active geometry. Arguments in pixels."""
import bpy,sys
from pathlib import Path
from mathutils import Vector as V
scene,frame,w,coords=sys.argv[sys.argv.index('--')+1:][:4]
p=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(p/'3d'/(scene+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene;s.frame_set(int(frame))
camera=s.camera
deps=bpy.context.evaluated_depsgraph_get()
width=int(w);height=round(width*.5625)
cam=camera.matrix_world
for loc in coords.split(','):
    u,v=map(float,loc.split('/'))
    x=(u+.5-width*.5)*36./width
    y=-(v+.5-height*.5)*36./width
    dr=cam.to_quaternion()@V((x,y,-camera.data.lens)).normalized()
    ray=s.ray_cast(deps,camera.location,dr,distance=500)
    if ray[0]:print(loc,' -> ',tuple(round(k,2) for k in ray[1]),ray[4].name,ray[4].material_slots[ray[4].data.polygons[ray[3]].material_index].name,flush=True)
    else:print(loc,' -- ',flush=True)

