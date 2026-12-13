"""Render an immutable, script-free scene, using 16 bit frames for the film intermediate."""
import os,bpy,time,sys,shutil,json
from pathlib import Path
start=time.time()
p=Path(__file__).resolve().parent.parent
args=sys.argv[sys.argv.index('--')+1:]
scene,seq,fs,w,spp,fmt=args[:6]
file=Path(scene)
if not file.is_absolute():file=p/'3d'/(scene+'.blend')
out=Path(os.environ.get('CASA_SPOOL',str(p)))/'render'/seq;out.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
s=bpy.context.scene
for im in bpy.data.images:
 if im.source!='FILE' or not im.users or im.packed_file:continue
 original=Path(bpy.path.abspath(im.filepath)).resolve()
 if '/work/' in str(original):
  cached=p/str(original).split('/work/')[-1]
  if cached.is_file() and cached!=original:
   im.filepath=str(cached)
   original=cached
 if sys.platform=='darwin' and original.is_file() and original.stat().st_flags&0x40000000:
  with original.open('rb') as f:
   if not f.read(2):raise RuntimeError(f'Asset has no local data: {im.name}')

prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.get_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
print('GPU_ONLY',[(d.name,d.type) for d in prefs.devices if d.use],flush=True)
assert sum(int(d.use) for d in prefs.devices)==1
s.cycles.device='GPU' if any(d.use for d in prefs.devices) else 'CPU'
s.render.engine='CYCLES'
s.render.resolution_percentage=100;s.render.resolution_x=int(w);s.render.resolution_y=round(int(w)*.5625)
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG' if fmt=='png' else 'JPEG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.quality=96;s.render.image_settings.compression=0 if fmt=='png' else 14
if s.world and s.world.name.startswith('Air over') and os.environ.get('CASA_AUTOMAP','0')=='0':
 s.world.cycles.sampling_method='MANUAL';s.world.cycles.sample_map_resolution=512
 print('Importance distribution of HDR skydome at 512, full-resolution light and camera paths',flush=True)
s.render.image_settings.color_depth='16' if fmt=='png' else '8'
s.cycles.tile_size=4096
s.cycles.samples=int(spp);s.cycles.adaptive_min_samples=min(int(spp),max(2,int(spp)//3))
s.cycles.adaptive_threshold=.017 if int(w)>=3000 else .039
s.cycles.use_adaptive_sampling=True
s.cycles.seed=123;s.cycles.use_animated_seed=False
if int(w)<1280:s.cycles.max_bounces=3
if os.environ.get('CASA_COMPUTE','') in ('gpu','denoise'):
 s.render.compositor_denoise_device='GPU'
 s.cycles.denoising_use_gpu=True
 if os.environ['CASA_COMPUTE']=='gpu':s.render.compositor_device='GPU'
 s.render.compositor_precision='FULL'
 print('COMPOSITOR',s.render.compositor_device,s.render.compositor_denoise_device,flush=True)
if os.environ.get('CASA_COMPUTE')=='cpu':
 s.cycles.device='CPU'
 s.render.compositor_device='CPU'
 s.render.compositor_denoise_device='CPU'
 s.cycles.denoising_use_gpu=False
 print('CPU PRELIGHT',flush=True)
if os.environ.get('CASA_SHUTTER'):
 s.render.motion_blur_shutter=float(os.environ['CASA_SHUTTER'])
 s.render.use_motion_blur=s.render.motion_blur_shutter>0.
if os.environ.get('CASA_CAP'):
 s.cycles.max_bounces=int(os.environ['CASA_CAP'])
if os.environ.get('CASA_FOG'):
 sys.path.insert(0,str(p/'src'))
 from air import veil
 veil(s,float(os.environ['CASA_FOG']))
if os.environ.get('CASA_STUDY'):
 sys.path.insert(0,str(p/'src'))
 from raw_air import prelight
 prelight(s,os.environ['CASA_STUDY'])
s.render.use_file_extension=True
miss=[i.name for i in bpy.data.images if (i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).is_file() and i.users>0)]
if miss:raise ValueError('Unresolved image dependencies '+str(miss))
plan=None
if len(args)>6 and args[6]!='-':
 plan=json.loads((p/'tools'/args[6]).read_text())
if os.environ.get('DIFFUSE'):s.cycles.diffuse_bounces=int(os.environ['DIFFUSE'])
frames=[]
for field in fs.split(','):
 vals=[int(x) for x in field.split(':')]
 frames+=list(range(vals[0],vals[1]+1,vals[2] if len(vals)>2 else 1)) if len(vals)>1 else vals
def power_ready():
 if sys.platform!='darwin' or fmt!='png' or len(frames)<4:return True
 import re,subprocess
 result=subprocess.run(['pmset','-g','batt'],text=True,stdout=subprocess.PIPE)
 m=re.search(r'(\d+)%',result.stdout)
 return 'Battery Power' not in result.stdout or not m or int(m[1])>35
import zlib
import numpy as np
from mathutils import Vector
class Vista:
 def __init__(self,s,seq,p):
    self.zone=p/'z2880'/seq
    self.zone.mkdir(parents=True,exist_ok=True)
    n=s.node_tree
    layer=next(k for k in n.nodes if k.type=='R_LAYERS')
    s.view_layers[0].use_pass_z=True
    cap=n.nodes.new('CompositorNodeMath')
    cap.operation='MINIMUM';cap.inputs[1].default_value=65504.
    n.links.new(layer.outputs['Depth'],cap.inputs[0])
    node=n.nodes.new('CompositorNodeOutputFile')
    node.base_path=str(self.zone)
    node.format.file_format='OPEN_EXR';node.format.color_depth='16';node.format.exr_codec='ZIP'
    try:node.format.color_mode='BW'
    except:node.format.color_mode='RGB'
    node.file_slots[0].path='Measure####'
    n.links.new(cap.outputs[0],node.inputs[0])
    self.node=node
 def measure(self,f,value,shutter,scene,s):
    deps=bpy.context.evaluated_depsgraph_get()
    cam=s.camera.evaluated_get(deps)
    camera=cam.matrix_world.copy()
    sun=next((o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN' and not o.hide_render),None)
    light=sun.matrix_world.to_quaternion()@Vector((0.,0.,1.)) if sun else Vector((.1,.1,1.))
    intensity=sun.data.energy if sun else 0.
    self.meta=dict(frame=f,sourceTime=value,requestedShutter=shutter,scene=scene,width=2880,height=1620,view=[list(row) for row in camera],lens=cam.data.lens,sun=list(light),power=intensity,iso=s.view_settings.exposure,
       shift=[cam.data.shift_x,cam.data.shift_y],sensor=cam.data.sensor_width,stop=cam.data.dof.aperture_fstop,focus=cam.data.dof.focus_distance,shutter=s.render.motion_blur_shutter)
    self.node.file_slots[0].path=f'Measure_{f:04d}_####'
 def read(self,f):
    raws=sorted(self.zone.glob(f'Measure_{f:04d}_*.exr'))
    assert raws,(f,str(self.zone))
    im=bpy.data.images.load(str(raws[0]),check_existing=False)
    w,h=im.size
    assert w>0 and h>0
    a=np.empty(len(im.pixels),'f')
    im.pixels.foreach_get(a)
    zz=a.reshape(h,w,-1)[::-1,:,0]
    x=np.floor((np.arange(2880)+.5)*w/2880).astype('i')
    y=np.floor((np.arange(1620)+.5)*h/1620).astype('i')
    z=np.clip(zz[y[:,None],x[None,:]],0.,65504.).astype('e')
    bpy.data.images.remove(im,do_unlink=True)
    print('DEPTH',f,float(z.min()),float(z.max()),float((z>56000).mean()),flush=True)
    assert (z>=0).all() and float(z.max())>2.
    for ext,data in [('z',zlib.compress(z,2)),('json',json.dumps(self.meta).encode())]:
        slot=self.zone/(str(f)+'.'+ext)
        tmp=slot.with_suffix('.tmp')
        tmp.write_bytes(data)
        tmp.replace(slot)
    for file in raws:file.unlink()


vista=Vista(s,seq,p)
for i,f in enumerate(frames):
 target=out/f'{f:04}.{fmt}'
 if target.exists() and target.stat().st_size>1024:continue
 if shutil.disk_usage(str(p)).free<3.9*(1024**3):raise RuntimeError('Less than 3.9 GiB space left')
 if not power_ready():
  print('POWER: protected checkpoint before frame',f,'with low battery. Waiting for mains.',flush=True)
  while not power_ready():time.sleep(65)
  print('POWER: resuming frame',f,flush=True)
 tick=time.time()
 value=plan[str(f)] if plan is not None else [f,None]
 when=value[0]
 base=int(when)
 s.frame_set(base,subframe=when-base)
 if value[1] is not None:
  s.render.motion_blur_shutter=value[1]
 if s.camera is None:raise RuntimeError('missing camera')
 if s.render.use_motion_blur:
  s.render.motion_blur_shutter=max(.045,s.render.motion_blur_shutter)
 bpy.context.view_layer.update()
 print('EXPOSE',f,s.frame_current_final,s.camera.name,round(s.camera.matrix_world[0][3],4),flush=True)
 scratch=out/f'temp_{f:04}.{fmt}';s.render.filepath=str(scratch)
 vista.measure(f,when,s.render.motion_blur_shutter,scene,s)
 status=bpy.ops.render.render(write_still=True)
 vista.read(f)
 if not scratch.exists() or scratch.stat().st_size<1024:raise ValueError('invalid render '+str(f))
 scratch.rename(target)
 print('RENDER',f,round(time.time()-tick,2),target.stat().st_size,'bytes',s.camera.name,flush=True)
 with (out/'frames.jsonl').open('a') as t:
  print(json.dumps({'input':file.name,'time':s.frame_current_final,'frame':f,'camera':s.camera.name,'dimensions':[int(w),int(w)*9//16],'seconds':round(time.time()-tick,4),'bytes':target.stat().st_size,'cap':int(spp)}),file=t)
print('END OF ROLL',seq,round(time.time()-start,2),flush=True)
