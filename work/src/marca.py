import bpy,sys
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
sname,sframes,names=sys.argv[sys.argv.index('--')+1:][:3]
bpy.ops.wm.open_mainfile(filepath=str(Path(__file__).resolve().parents[1]/'3d'/f'{sname}.blend'),load_ui=False,use_scripts=False)
s=bpy.context.scene
s.render.resolution_x=960;s.render.resolution_y=540
def pt(v):return ','.join('%.2f'%q for q in v)
found=[o for o in s.objects if any(o.name.startswith(u) for u in names.split('/'))]
for t in map(int,sframes.split(',')):
    s.frame_set(t)
    p=s.camera.matrix_world.translation
    a=s.camera.matrix_world.to_quaternion()@Vector((0.,0.,-1.))
    d=s.camera.data.dof.focus_distance
    print(t,s.camera.name[:4],pt(p),pt(p+a*d),round(s.camera.data.lens,2),flush=True)
    for obj in found:
        if obj.hide_render:continue
        q=obj.matrix_world.translation
        x,y,z=world_to_camera_view(s,s.camera,q)
        print(' >',obj.name[:23],pt(q),round(x*960),round(540-y*540),flush=True)

