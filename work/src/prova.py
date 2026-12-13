"""Frame crop tests for the geometry behind the timber centring."""
import os, sys, pathlib,bpy
root=pathlib.Path(__file__).resolve().parent.parent
opts=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(root/'3d'/(opts[0]+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
s.render.resolution_x=1536;s.render.resolution_y=864;s.render.resolution_percentage=100
s.frame_set(114)
s.cycles.device='CPU';s.cycles.samples=5;s.cycles.adaptive_min_samples=3
s.render.compositor_device='CPU';s.cycles.denoising_use_gpu=False;s.render.compositor_denoise_device='CPU'
s.render.use_border=True;s.render.use_crop_to_border=True
s.render.border_min_x=.333;s.render.border_max_x=.571;s.render.border_min_y=.561;s.render.border_max_y=.894
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8'
s.render.use_persistent_data=True
for variant in opts[1:]:
    s.render.use_compositing=variant not in ('raw','plain','still','filler')
    s.cycles.max_bounces=6 if variant=='long' else 3
    s.render.use_motion_blur=variant not in ('still','filler')
    if variant=='filler':
        m=bpy.data.materials.get('Montjuïc • voussoir')
        for o in s.objects:
            if o.name.startswith('Seven radial chapels'):
                for slot in o.material_slots:slot.material=m
    if variant=='plain':s.cycles.use_denoising=False
    print('TEST',variant,flush=True)
    s.render.filepath=str(root/'qa'/('test114-'+opts[0]+'-'+variant+'.png'))
    bpy.ops.render.render(write_still=True)

