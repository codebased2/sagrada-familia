"""Take a window screenshot from a throwaway instance of Blender. Never render or save the scene."""
import os,bpy,sys,math,json,csv,traceback,time
from pathlib import Path
from mathutils import Vector
from bpy_extras.view3d_utils import location_3d_to_region_2d
W=Path(__file__).resolve().parents[1]
Q=W/'qa/mirada'
params=sys.argv[sys.argv.index('--')+1:]
token,style=params[:2]
k,n=token.split('.')
row=next(v for v in csv.DictReader((W/'frame-index.csv').open()) if v['Sequence']==k and v['Sequence frame']==n)
assert Path(bpy.data.filepath).stem==row['Scene']
C=bpy.context;P=C.preferences;S=C.scene
P.view.show_splash=False
P.filepaths.use_auto_save_temporary_files=False
def log(*args):
    print(' •',*args,flush=True)
def areas():
    w=C.window_manager.windows[0]
    a=next(a for a in w.screen.areas if a.type=='VIEW_3D')
    reg=next(r for r in a.regions if r.type=='WINDOW')
    return w,a,reg,a.spaces.active
def setup():
    w,a,reg,v=areas()
    log(os.getpid(),row,w.width,w.height,P.system.ui_scale,P.system.pixel_size)
    log([(ar.type,ar.width,ar.height) for ar in w.screen.areas])
    S.render.resolution_x=3840;S.render.resolution_y=2160;S.render.resolution_percentage=100
    t=float(row['Animation frame']);S.frame_set(math.floor(t),subframe=t%1)
    if row['Shutter']:S.render.motion_blur_shutter=float(row['Shutter'])
    if row['Sample limit']:S.cycles.samples=int(row['Sample limit'])
    C.view_layer.update()
    cam=S.camera;cnt=[0,0,0];diff=[]
    for ob in S.objects:
        if ob.select_get():ob.select_set(False)
        if ob.type in {'LIGHT','CAMERA','EMPTY','ARMATURE','SPEAKER'}:continue
        if ob.hide_render!=ob.hide_viewport or ob.hide_get():
            if len(diff)<10:diff.append((ob.name,ob.hide_render,ob.hide_viewport,ob.hide_get()))
            if ob.hide_render:cnt[0]+=1
            else:cnt[1]+=1
            ob.hide_viewport=ob.hide_render
            if not ob.hide_render:ob.hide_set(False)
        if ob.type=='VOLUME' or ob.display_type=='BOUNDS' or (ob.type=='MESH' and not ob.visible_camera and not ob.is_instancer):
            ob.hide_set(True);cnt[2]+=1
    C.view_layer.update()
    log('visibility',cnt,diff)
    log('camera',cam.name,cam.data.lens,cam.matrix_world.translation,cam.data.shift_x,cam.data.shift_y,cam.data.clip_end)
    C.view_layer.objects.active=cam;cam.select_set(True)
    r=v.region_3d
    v.shading.type='SOLID';v.shading.light='STUDIO';v.shading.color_type='SINGLE'
    h=v.shading;h.studio_light='studio.sl';h.single_color=(.7,.68,.65)
    h.show_cavity=True;h.cavity_type='BOTH';h.curvature_ridge_factor=1.55;h.curvature_valley_factor=1.74
    h.cavity_ridge_factor=1.;h.cavity_valley_factor=1.55;h.show_specular_highlight=False
    h.show_object_outline=False;h.show_shadows=False;h.use_dof=False
    if style in ('plaster','classic'):
        h.studio_light='paint.sl' if style=='plaster' else 'studio.sl'
        h.single_color=(.69,.68,.65)
        h.show_shadows=True;h.shadow_intensity=.375
        h.curvature_ridge_factor=1.12;h.curvature_valley_factor=1.34
        h.cavity_ridge_factor=.65;h.cavity_valley_factor=1.7
        h.show_specular_highlight=False
    if style in ('clay','cam','clean'):
        h.cavity_valley_factor=1.7;h.curvature_ridge_factor=1.23;h.curvature_valley_factor=1.44
    if style in ('cam','clean'):
        h.show_shadows=False;h.studio_light='studio.sl'
        h.single_color=(.76,.75,.71);h.show_specular_highlight=True
    v.clip_start=.04;v.clip_end=30000
    v.show_gizmo=True;v.show_region_ui=False;v.show_region_toolbar=True
    v.overlay.show_overlays=True;v.overlay.show_stats=True;v.overlay.show_text=True
    for name in ('floor','axis_x','axis_y','axis_z','outline_selected','object_origins','object_origins_all','relationship_lines','cursor','extras','bones','motion_paths','annotation','camera_guides'):
        setattr(v.overlay,'show_'+name,False)
    cam.data.show_passepartout=True;cam.data.passepartout_alpha=.90
    v.camera=cam;r.view_rotation=cam.matrix_world.to_quaternion()
    dist=max(2.,cam.data.dof.focus_distance)
    r.view_location=cam.matrix_world @ Vector((0,0,-dist));r.view_distance=dist
    r.view_perspective='CAMERA'
    ratio=min(.957,(reg.height-62)/reg.width*16./9.*.985)
    if style=='clean':
        P.system.viewport_aa='16'
        v.overlay.show_overlays=False;v.show_gizmo=False;v.show_region_toolbar=False
        v.show_region_tool_header=False;v.show_region_hud=False
        h.show_specular_highlight=False;h.curvature_ridge_factor=1.2;h.curvature_valley_factor=1.45
        ratio=3936/reg.width
        if ratio>.95:ratio=.915
    r.view_camera_zoom=50.*(2*math.sqrt(ratio)-math.sqrt(2));r.view_camera_offset=(0.,0.)
    for ar in w.screen.areas:
        if ar.type=='PROPERTIES':ar.spaces.active.context='RENDER'
        if ar.type=='DOPESHEET_EDITOR':
            reg2=next(reg for reg in ar.regions if reg.type=='WINDOW')
            with C.temp_override(window=w,area=ar,region=reg2):
                if bpy.ops.action.view_all.poll():bpy.ops.action.view_all()
        ar.tag_redraw()
    log('prepared',reg.width,reg.height,len(S.objects),S.statistics(C.view_layer))
def capture(tag):
    w,a,reg,v=areas()
    def corner(p):
        pix=location_3d_to_region_2d(reg,v.region_3d,S.camera.matrix_world.normalized() @ p)
        return [reg.x+pix.x,w.height*P.system.pixel_size-reg.y-pix.y] if pix else [-1,-1]
    corners=[corner(p) for p in S.camera.data.view_frame(scene=S)]
    log('window',w.width,w.height,'box',corners)
    name=Q/(token+'-'+tag)
    with C.temp_override(window=w,area=a,region=reg):
        result=bpy.ops.screen.screenshot(filepath=str(name)+'.png',check_existing=False)
    with open(str(name)+'.json','w') as f:
        json.dump({'size':[w.width,w.height],'camera':S.camera.name,'cameraFrame':corners,'shot':row,'meshStats':S.statistics(C.view_layer)},f,indent=2)
    log(result,name)
def step():
    global stage
    try:
        if stage==0:
            setup();stage=1;return 3.75
        if stage==1:
            if style=='clean':
                stage=2
                return 1.9
            for ar in areas()[0].screen.areas:
                if ar.type=='VIEW_3D':
                    ar.spaces.active.overlay.show_stats=False;ar.spaces.active.overlay.show_stats=True
                    ar.tag_redraw()
                if ar.type=='PROPERTIES':
                    try:ar.spaces.active.context='DATA'
                    except TypeError:pass
                    ar.tag_redraw()
            stage=2;return 2.4
        if stage==2:
            w,a,reg,v=areas()
            if v.region_3d.view_perspective!='CAMERA' or S.camera!=C.view_layer.objects.active:
                log('changed focus, resetting camera')
                setup()
                return 1.75
            capture(style);stage=3
            if style in ('clay','clean'):return .1
            w,a,reg,v=areas()
            v.overlay.show_overlays=False;v.show_gizmo=False;v.show_region_toolbar=False
            v.shading.show_shadows=False;v.shading.studio_light='studio.sl'
            v.shading.cavity_valley_factor=1.72;v.shading.curvature_valley_factor=1.5
            v.shading.curvature_ridge_factor=1.32
            a.tag_redraw()
            return 2.6
        if stage==3 and style not in ('clay','clean'):
            capture(style+'-plate');stage=4;return .1
        log('OK')
        os._exit(0)
    except BaseException:
        traceback.print_exc();sys.stderr.flush();os._exit(1)
stage=0
bpy.app.timers.register(step,first_interval=.6)
