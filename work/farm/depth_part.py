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

