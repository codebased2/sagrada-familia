"""Block inspection. Resolve only the active sling over the sixth pier."""
import sys,os,math,bpy
from pathlib import Path
s=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(s/'3d'/'02_Peo.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
sc.frame_set(76)
for o in sc.objects:
    c=o.matrix_world.translation
    if abs(c.x+7.35)<.87 and 22.9<c.y<27.9 and o.animation_data and any(w in o.name for w in ['Quadernals','Corriola','Gafes','Tambor','Biga','dovella']):
        print("RIG",o.name,tuple(round(x,3) for x in c),o.parent and o.parent.name,flush=True)
        for k in o.animation_data.action.fcurves:
            if k.data_path in ('location','scale') and k.array_index==2:print(k.data_path,[(round(i.co[0]),round(i.co[1],2)) for i in k.keyframe_points if 70<=i.co[0]<=89])

