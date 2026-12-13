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
    if ray[0]:
        o=ray[4];i=ray[3];face=o.data.polygons[i];m=o.data.materials[face.material_index].name
        print(loc,o.name,i,m,'axis',*(round(j,3) for j in ray[2]),'pos',tuple(round(k,3) for k in ray[1]),flush=True)
        if loc in ('87/106','92/109','967/359'):print([tuple(round(j,3) for j in (o.matrix_world@o.data.vertices[v].co)) for v in face.vertices])
    else:print('---')

