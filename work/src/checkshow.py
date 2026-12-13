from pathlib import Path
import bpy,sys
name=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=str(Path('3d',name+'.blend').resolve()),load_ui=False,use_scripts=False)
for o in bpy.context.scene.objects:
 if not any(s in o.name for s in ['139_03.079','26_10.052','26_10.051','139_03.094','Tend • man-in-waistcoat.002']):continue
 print('Check',o.name,o.hide_render,o.animation_data,flush=True)
 if not o.animation_data or not o.animation_data.action:continue
 act=o.animation_data.action
 print('Act',act.name,len(act.fcurves),act.users,flush=True)
 for cu in act.fcurves:
    print(cu.data_path,len(cu.keyframe_points),tuple(cu.range()),[(round(k.co.x,2),k.co.y) for k in cu.keyframe_points][:6],round(cu.evaluate(428),2),round(cu.evaluate(457),2),flush=True)
