#!/usr/bin/env python3
"""Cluj airport film: one scene, one clock. Blender as a module (pip install bpy).

  python3 film.py --still F out.png [--view "x,y,z,tx,ty,tz,lens"] [--w 480 --h 270 --spp 3]
  python3 film.py --anim F0 F1 frames_dir [--step K] [--w 960 --h 540 --spp 8]      # resumable numbered frames
  python3 film.py --save film.blend --still 0 --norender                           # the scene as it stands at one frame
  blender -b -P film.py -- --anim 0 5760 frames --w 1920 --h 1080 --spp 64 --device GPU   # the same, inside Blender
  ... --slice I N                                                                  # this machine renders frames with index % N == I

The clock lives in this script, not in the .blend: every frame, apply(f) asks each module what exists in that year.
A saved .blend is the scene at one frame (everything from other years is there, hidden). Render the film from here.

Modules in modules/mod_*.py are loaded in the order of MODULES when their file exists.
"""
import sys, os, argparse, importlib, time
ap = argparse.ArgumentParser(); ap.add_argument('out', nargs='?'); ap.add_argument('--still', type=int); ap.add_argument('--anim', nargs=2, type=int)
ap.add_argument('--step', type=int, default=1); ap.add_argument('--view'); ap.add_argument('--w', type=int, default=480); ap.add_argument('--h', type=int, default=270)
ap.add_argument('--spp', type=int, default=3); ap.add_argument('--save'); ap.add_argument('--norender', action='store_true'); ap.add_argument('--only', nargs='*')
ap.add_argument('--device', default='CPU', choices=['CPU', 'GPU']); ap.add_argument('--slice', nargs=2, type=int, default=[0, 1]); ap.add_argument('--no-persist', action='store_true')
A = ap.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else None)       # after '--' when run inside Blender
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, 'modules')]
import lib
from lib import *
import camera
MODULES = ['mod_airfield', 'mod_terminals', 'mod_extension']
ctx = lib.Ctx(); mods = []
for name in (A.only or MODULES):
    if os.path.exists(os.path.join(HERE, 'modules', name+'.py')):
        t0 = time.time(); m = importlib.import_module(name); m.build(ctx); mods.append(m); print('built', name, '%.1f s' % (time.time()-t0), flush=True)
if not any(m.__name__ == 'mod_airfield' for m in mods):            # stand-in ground so a module can be tested alone
    b = Batch('Stand-in ground', 'grass'); b.quad((-2600,-2600,-.06), (2600,-2600,-.06), (2600,2600,-.06), (-2600,2600,-.06)); b.done()
    b = Batch('Stand-in apron', 'apron'); b.quad((-90,-160,0), (330,-160,0), (330,9,0), (-90,9,0)); b.done()

# ---------------------------------------------------------------- blue-hour sky (one look for the whole film)
w = bpy.data.worlds.new('Sky'); S.world = w
try: w.use_nodes = True
except Exception: pass
n, l = w.node_tree.nodes, w.node_tree.links; bg = n.get('Background') or n.new('ShaderNodeBackground')
tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); env = n.new('ShaderNodeTexEnvironment')
env.image = bpy.data.images.load(os.path.join(AS, 'qwantani_dusk_2_puresky.hdr'))
l.new(tc.outputs['Generated'], mp.inputs[0]); l.new(mp.outputs[0], env.inputs[0])
cl_ = n.new('ShaderNodeVectorMath'); cl_.operation = 'MINIMUM'; cl_.inputs[1].default_value = (6, 6, 6); l.new(env.outputs[0], cl_.inputs[0])
tn = n.new('ShaderNodeVectorMath'); tn.operation = 'MULTIPLY'; l.new(cl_.outputs[0], tn.inputs[0]); tn.inputs[1].default_value = (.32, .60, 1.45)
l.new(tn.outputs[0], bg.inputs[0]); mp.inputs['Rotation'].default_value[2] = math.radians(125); bg.inputs[1].default_value = .20

cam = bpy.data.cameras.new('film'); cam.clip_start = .5; cam.clip_end = 20000; CAM = bpy.data.objects.new('CAM_film', cam); S.collection.objects.link(CAM); S.camera = CAM
def apply(f):
    ctx.frame = f
    if A.view:
        v = [float(q) for q in A.view.split(',')]; loc, tgt, cam.lens, cam.shift_y = V(v[:3]), V(v[3:6]), v[6], 0
    else:
        loc, tgt, cam.lens, cam.shift_y = camera.pose(ctx, f)
    CAM.location = loc; CAM.rotation_euler = (V(tgt)-V(loc)).to_track_quat('-Z', 'Y').to_euler()
    for m in mods: m.apply(ctx, f)
    y = ctx.year(f)                                              # earlier dusk for the unlit decades, easing to full blue hour by 2009
    S.view_settings.exposure = .75+(.9 if y <= 1962 else .9-.4*ramp(y, 1962, 1972) if y <= 1972 else .5 if y <= 2006 else .5*(1-ramp(y, 2006, 2009)))

S.render.engine = 'CYCLES'; cy = S.cycles; cy.samples = A.spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.adaptive_min_samples = min(4, A.spp)
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'
cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.transparent_max_bounces = 24
cy.sample_clamp_indirect = 4; cy.sample_clamp_direct = 40; cy.caustics_reflective = False; cy.caustics_refractive = False; cy.use_light_tree = True; cy.seed = 7; cy.use_animated_seed = False
S.render.resolution_x, S.render.resolution_y = A.w, A.h; S.render.use_persistent_data = not A.no_persist; S.render.fps = FPS; S.frame_start = 0; S.frame_end = ctx.N-1
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .75
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.compression = 20; S.render.threads_mode = 'AUTO'
if A.device == 'GPU':                                             # untested here (no GPU in the build machine)
    pr = bpy.context.preferences.addons['cycles'].preferences
    for kind in ('METAL', 'OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try:
            pr.compute_device_type = kind; pr.get_devices()
            if any(d.type == kind for d in pr.devices):
                for d in pr.devices: d.use = d.type == kind
                cy.device = 'GPU'; print('GPU', kind, flush=True); break
        except Exception: pass
    else: print('no GPU found, rendering on CPU', flush=True)
print('tris', sum(len(p.vertices)-2 for o in S.objects if o.type == 'MESH' for p in o.data.polygons), 'objects', len(S.objects), flush=True)
if A.save:
    S.frame_set(A.still or 0); apply(A.still or 0); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(A.save), compress=True)
if not A.norender:
    if A.anim:
        os.makedirs(A.out, exist_ok=True)
        for f in range(A.anim[0], A.anim[1], A.step):
            if (f-A.anim[0])//A.step % A.slice[1] != A.slice[0]: continue
            fp = os.path.join(os.path.abspath(A.out), '%04d.png' % f)
            if os.path.exists(fp): continue
            t0 = time.time(); S.frame_set(f); apply(f); S.render.filepath = fp+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(fp+'.tmp.png', fp)
            print('FRAME %d %.1f s year %.2f' % (f, time.time()-t0, ctx.year(f)), flush=True)
    elif A.still is not None:
        S.frame_set(A.still); apply(A.still); S.render.filepath = os.path.abspath(A.out); bpy.ops.render.render(write_still=True); print('year %.2f chapter %s' % (ctx.year(A.still), ctx.chapter(A.still)['id']))
