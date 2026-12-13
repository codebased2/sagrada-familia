"""Build the remote render driver from our tested local driver, preserving
world-space lighting, convergence and camera-synchronised DOF."""
from pathlib import Path
p=Path(__file__).parent.parent
s=(p/'src'/'render.py').read_text()
s=s.replace("prefs.compute_device_type='METAL'", "prefs.compute_device_type='OPTIX'").replace("for d in prefs.devices:d.use=d.type=='METAL'", """for d in prefs.devices:d.use=d.type=='OPTIX'
print('GPU_ONLY',[(d.name,d.type) for d in prefs.devices if d.use],flush=True)
assert sum(int(d.use) for d in prefs.devices)==1""")
s=s.replace('frames=[]',"""plan=None
if len(args)>6 and args[6]!='-':
 plan=json.loads((p/'tools'/args[6]).read_text())
if os.environ.get('DIFFUSE'):s.cycles.diffuse_bounces=int(os.environ['DIFFUSE'])
frames=[]""")
s=s.replace("s.frame_set(f);bpy.context.view_layer.update()", """value=plan[str(f)] if plan is not None else [f,None]
 when=value[0]
 base=int(when)
 s.frame_set(base,subframe=when-base)
 if value[1] is not None:
  s.render.motion_blur_shutter=value[1]
 if s.camera is None:raise RuntimeError('missing camera')
 if s.render.use_motion_blur:
  s.render.motion_blur_shutter=max(.045,s.render.motion_blur_shutter)
 bpy.context.view_layer.update()
 print('EXPOSE',f,s.frame_current_final,s.camera.name,round(s.camera.matrix_world[0][3],4),flush=True)""")
s=s.replace("'input':file.name,", "'input':file.name,'time':s.frame_current_final,")
(p/'farm'/'optic.py').write_text(s)

