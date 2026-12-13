"""Report lighting metadata, camera bearings and focus from local scene files."""
import bpy,os,sys,math
from mathutils import Vector
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view as project
root=Path(__file__).resolve().parents[1]
for study in sys.argv[sys.argv.index('--')+1:]:
    name,times=study.split('/')
    bpy.ops.wm.open_mainfile(filepath=str(root/'3d'/(name+'.blend')),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    print('Scene',name,len(sc.objects))
    print('Sky',[(n.type,n.name,n.label[:32])for n in sc.world.node_tree.nodes if n.type in ('BACKGROUND','MAPPING','VALUE','TEX_ENVIRONMENT') or n.label])
    print('Luminaires',[(o.name,o.data.name)for o in sc.objects if o.type=='LIGHT' and (o.data.type=='SUN' or o.name.startswith('Corona'))][:9])
    star=next((o for o in sc.objects if o.name.startswith('Estel de vidre')),None)
    print('Star',star,[m.name for m in bpy.data.materials if 'Estel • vidre' in m.name])
    for f in map(float,times.split(',')):
        sc.frame_set(int(f),subframe=f-int(f))
        cam=sc.camera
        z=project(sc,cam,star.matrix_world.translation) if star else (0,0,0)
        print('CAM',f,cam.name[:8],'iso',round(sc.view_settings.exposure,2),'position',tuple(round(k,2)for k in cam.matrix_world.translation),'focal',round(cam.data.lens,1),'star',tuple(round(k,3)for k in z),'sun',[(round(o.data.energy,3),tuple(round(c,3) for c in o.data.color))for o in sc.objects if o.type=='LIGHT'and o.data.type=='SUN'])

