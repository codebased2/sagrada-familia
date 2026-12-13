from pathlib import Path
import bpy,sys
import numpy as np
name=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=str(Path('3d',name+'.blend').resolve()),load_ui=False,use_scripts=False)
for o in bpy.context.scene.objects:
 if o.type!='MESH':continue
 if not o.animation_data or not o.animation_data.action:continue
 vis=o.animation_data.action.fcurves.find('hide_render')
 if not vis:continue
 a,b=vis.range()
 if b<380 or a>526:continue
 if any(x in o.name for x in ['Ofici','Tend • man-in-waistcoat','Galera • centrador','Taulons •','Peus drets','Cripta','Muntants • 09','Galera • centrador','Corriola','Cordes i nusos']):
    print('data',o.name,tuple(round(p,2) for p in o.location),[(round(p.co.x,2),p.co.y,p.interpolation[:2])for p in vis.keyframe_points],tuple(round(p,2)for p in o.bound_box[0]),tuple(round(p,2)for p in o.bound_box[6]),o.parent.name if o.parent else '.',flush=True)
