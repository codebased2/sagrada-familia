"""Trace actual working surfaces under foot and the field of view of a lens.
The active render depsgraph is inspected on a disposable working instance."""
import numpy as np,bpy,sys
from pathlib import Path
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view as project
p=Path(__file__).resolve().parent.parent
args=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(p/'3d'/(args[0]+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
for f in map(int,args[1].split(',')):
    s.frame_set(f)
    cam=s.camera
    # Include only renderable items within this metre crop for the diagnostic.
    print('frame',f,cam.name)
    dg=bpy.context.evaluated_depsgraph_get()
    for o in s.objects:
        if o.type!='MESH' or o.hide_render:continue
        loc=o.matrix_world.translation
        if o.parent or not (41<loc.x<49.95 and -24.<loc.y<1.71 and loc.z<8.):continue
        aim=project(s,cam,loc)
        if aim.x<-.12 or aim.x>1.12:continue
        if not any(k in o.name.lower() for k in ['ofici','home','persona','paleta','dona','treball','walk','worker','body','actor','pedrer','man','guia','haul','gest','vest']):continue
        g=o.evaluated_get(dg)
        m=g.data
        pt=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',pt);pt=pt.reshape(-1,3)
        M=np.array(o.matrix_world)
        vs=(pt@M[:3,:3].T)+M[:3,3]
        foot=vs[:,2].min()
        if vs[:,2].max()-foot<.8:continue
        print(o.name,tuple(round(i,3) for i in loc),'feet',round(foot,3),'projection',round(aim.x,3),round(1-aim.y,3))
        for side in [-.15,0,.15]:
            P=loc+V((0.,side,.58));d=V((0,0,-1))
            result=s.ray_cast(dg,P,d,distance=1.2)
            print('  ',side,round(result[1].z,3),result[4].name if result[0] else '--')
    for x,y in [(44.24,-18.166),(44.077,-18.19),(44.129,-8.364),(45.31,-12.635)]:
        arr=[]
        for side in [-.17,0,.17]:
            pt=V((x+side,y,.261));result=s.ray_cast(dg,pt,V((0,0,-1)),distance=1.441)
            arr.append((round(result[1].z,3),result[4].name if result[0] else '--'))
        print('support',x,y,arr)

