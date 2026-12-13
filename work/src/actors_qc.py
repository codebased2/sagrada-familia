"""List active actors above works, and the actual support geometry underneath."""
import bpy,sys,math
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view as project
from mathutils import Vector as V
name,*times=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(Path('3d',name+'.blend').resolve()),load_ui=False,use_scripts=False)
sc=bpy.context.scene
for f in map(int,times):
    sc.frame_set(f);bpy.context.view_layer.update()
    print('CHECK',f,flush=True)
    m=sc.camera
    seen=[]
    for o in sc.objects:
        if o.type!='MESH' or o.hide_render:continue
        c=o.matrix_world@V((0.,0.,0.))
        minco=V(o.bound_box[0]);maxco=V(o.bound_box[6])
        p=o.matrix_world@((minco+maxco)*.5)
        if p.z<30:continue
        d=project(sc,m,p)
        if not (-.02<d.x<1.02 and .2<d.y<1.16 and d.z>0):continue
        if max(o.dimensions)>3.411 or max(o.dimensions)<.726:continue
        r=lambda v:tuple(round(a,2)for a in v)
        seen.append((1-d.y,round(d.x*1152),round((1-d.y)*648),o.name,o.data.name[:38],r(p),o.parent.name if o.parent else '.',r(o.dimensions),str(o.hide_render)))
    for row in sorted(seen)[:22]:print(round(row[0],2),*row[1:],flush=True)
