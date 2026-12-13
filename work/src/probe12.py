"""A pair of linear HDR incident-light probes at the two guide positions.
These probes see the real dynamic sky, city, deck, wall, moving mass and
bounce boards of this setup. They never see the actors being shaded."""
from pathlib import Path
import bpy,sys,json,math
from mathutils import Vector,Euler
base=Path(__file__).resolve().parents[1]
source=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=str(base/'3d'/(source+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
s.cycles.device='CPU';s.cycles.samples=24;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3
s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.resolution_x=256;s.render.resolution_y=128
s.render.use_compositing=False;s.render.use_motion_blur=False
s.render.film_transparent=False
s.render.use_persistent_data=True
s.render.image_settings.file_format='OPEN_EXR'
s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='32'
for m in list(s.timeline_markers):s.timeline_markers.remove(m)
lens=bpy.data.cameras.new('Camp de radiància')
lens.type='PANO';lens.panorama_type='EQUIRECTANGULAR';lens.clip_start=.023;lens.clip_end=18571
cam=bpy.data.objects.new('Camp de radiància',lens);s.collection.objects.link(cam)
s.camera=cam
for name in ['ajustador','oficial']:
    person=bpy.data.objects[name]
    for ob in [person]+list(person.children_recursive):
        ob.animation_data_clear()
        ob.hide_render=True
s.frame_set(1193)
for name in ['ajustador','oficial']:
    person=bpy.data.objects[name]
    cam.rotation_euler=(math.pi/2,0.,person.rotation_euler.z)
    # use the mid-back point, outside the harness
    cam.location=person.matrix_world@Vector((0.,.119,.719))
    print(name,cam.location,cam.rotation_euler,flush=True)
    s.render.filepath=str(base/'qa'/'irradiance'/(name+'_'+source+'.exr'))
    bpy.ops.render.render(write_still=True)

