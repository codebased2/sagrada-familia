"""Check line of sight to the solar disc vs panel, jib, shoulder and lintel."""
import bpy,sys
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
take=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=str(Path.cwd()/('3d/'+take+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
p=next(i for i in s.objects if i.name.startswith('Sol · 32'))
sun=next(i for i in s.objects if i.type=='LIGHT' and i.data.type=='SUN')
for f in range(1163,1201):
    s.frame_set(f);deps=bpy.context.evaluated_depsgraph_get()
    c=s.camera;pt=p.matrix_world.translation
    xy=world_to_camera_view(s,c,pt)
    d=(pt-c.location).normalized();light=sun.matrix_world.to_quaternion()@V((0,0,1))
    ray=s.ray_cast(deps,c.location,d,distance=1990)
    first='SOL' if not ray[0] else ray[4].name
    print(f,round(xy.x*1160),round((1-xy.y)*652),round(c.location.z,3),round(d.angle(light)*57.296,3), first,flush=True)
