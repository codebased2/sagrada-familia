"""Validate light trajectories and pin render settings in an immutable edit scene."""
from pathlib import Path
import mathutils,bpy,sys
base=Path(__file__).resolve().parents[1]/'3d'
old,new,samples=sys.argv[sys.argv.index('--')+1:][:3]
bpy.ops.wm.open_mainfile(filepath=str(base/(old+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
extra=sys.argv[sys.argv.index('--')+4:]
if len(extra)>=2:
 s.frame_start=int(extra[0]);s.frame_end=int(extra[1])
 s.frame_set(int(extra[2]) if len(extra)>2 else s.frame_start)
 bpy.context.view_layer.update()
 print('Shooting range',s.frame_start,s.frame_end,s.camera.name)
for ob in s.objects:
    if ob.type!='LIGHT' or ob.data.type!='SUN' or not ob.animation_data:continue
    act=ob.animation_data.action
    qc=sorted([x for x in act.fcurves if x.data_path=='rotation_quaternion'],key=lambda a:a.array_index)
    if len(qc)!=4:continue
    last=None
    for kf in zip(*(q.keyframe_points for q in qc)):
        q=mathutils.Quaternion(tuple(a.co.y for a in kf))
        if last is not None and q.dot(last)<0:
            print('CORRECTION',kf[0].co.x,q.dot(last),flush=True)
            q.negate()
            for a in kf:a.co.y*=-1
        last=q
    for c in qc:c.update()
    from math import asin,degrees
    elev=[]
    for f in range(s.frame_start,s.frame_end+1):
        q=mathutils.Quaternion(tuple(c.evaluate(f) for c in qc))
        q.normalize()
        v=q@mathutils.Vector((0,0,1))
        elev.append(degrees(asin(max(-1,min(1,v.z)))))
    print('Solar elevation • min/max',min(elev),max(elev))
# A sampled importance distribution. The lighting and sky textures remain at full resolution.
# All sub-degree highlights are already separate luminaries and are sampled directly.
if s.world and s.world.name.startswith('Air over'):
 s.world.cycles.sampling_method='MANUAL'
 s.world.cycles.sample_map_resolution=512
 print('World MIS',s.world.cycles.sample_map_resolution)
s.cycles.samples=int(samples)
s.cycles.adaptive_threshold=.017;s.cycles.adaptive_min_samples=int(samples)//3
s.cycles.seed=123;s.cycles.use_animated_seed=False
s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100
s.render.fps=24;s.render.fps_base=1
s.render.compositor_precision='FULL';s.render.compositor_device='GPU';s.render.compositor_denoise_device='GPU';s.cycles.denoising_use_gpu=True
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.color_depth='16'
s.render.image_settings.compression=0
if (base/(new+'.blend')).exists():raise RuntimeError('Please use a new master name')
bpy.ops.wm.save_as_mainfile(filepath=str(base/(new+'.blend')),compress=True,relative_remap=True)
