"""An on-set second camera locked to the lens of the handheld body in shot 10.
Each still on the physical screen represents the scene at the same instant.
The viewfinder’s live feed is a short consecutive image sequence."""
import sys,os
from pathlib import Path
import bpy,math
from mathutils import Vector
from math import radians as deg
root=Path(__file__).resolve().parents[1]
args=sys.argv[sys.argv.index('--')+1:]
scene,output,action,seq=args[:4]
bpy.ops.wm.open_mainfile(filepath=str(root/'3d'/(scene+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
phone=next(o for o in s.objects if o.name.startswith('Càmera de butxaca'))
if action=='shoot':
    s.timeline_markers.clear()
    d=bpy.data.cameras.new('Òptica del visitant • 28 mm equivalent')
    c=bpy.data.objects.new(d.name,d);s.collection.objects.link(c)
    c.parent=phone;c.location=(.054,-.009,.021)
    c.rotation_mode='QUATERNION'
    c.rotation_quaternion=Vector((0.,-1.,0.)).to_track_quat('-Z','Y')
    d.lens=27.331;d.sensor_width=36;d.clip_start=.03;d.clip_end=181.;d.dof.use_dof=False
    s.camera=c;s.frame_start=932;s.frame_end=1012
    s.render.use_motion_blur=False
    s.cycles.max_bounces=4
    s.cycles.diffuse_bounces=1
    s.view_settings.exposure=-.741
    s.frame_set(990)
if action=='fit':
    folder=root/'render'/seq
    paths=[folder/('%04d.jpg'%f) for f in range(932,1013)]
    assert all(p.is_file() for p in paths)
    m=bpy.data.materials['Pantalla • reflex'];nt=m.node_tree
    base=nt.nodes.get('Principled BSDF')
    im=bpy.data.images.load(str(paths[0]),check_existing=True)
    im.source='SEQUENCE'
    tx=nt.nodes.new('ShaderNodeTexImage');tx.image=im;tx.location=(-632,221)
    tx.image_user.frame_start=932;tx.image_user.frame_duration=81
    tx.image_user.frame_offset=931
    tx.image_user.use_auto_refresh=True
    tx.extension='EXTEND'
    nt.links.new(tx.outputs['Color'],base.inputs['Emission Color'])
    e=base.inputs['Emission Strength']
    for f,val in [(932,.194),(946,.311),(951,.642),(957,.782),(965,1.251),(974,1.351),(977,1.271),(979,1.236),(980,.016),(981,.017),(982,1.094),(985,1.346),(1012,1.297)]:
        e.default_value=val;e.keyframe_insert('default_value',frame=f-7)
    base.inputs['Base Color'].default_value=(.004,.006,.008,1.)
    base.inputs['Roughness'].default_value=.146
    base.inputs['Metallic'].default_value=.319
    base.inputs['Coat Weight'].default_value=.093
    base.inputs['Coat Roughness'].default_value=.117
    s.frame_set(983)
    print('Optics',s.camera.name)
path=root/'3d'/(output+'.blend')
if path.exists():raise RuntimeError('Use a new plate')
bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=True)

