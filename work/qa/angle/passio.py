"""Screen capture in the Blender UI. Work on the in-memory file only."""
import os,bpy,sys,math,json,traceback,time,collections
from pathlib import Path
from mathutils import Matrix,Vector
from bpy_extras.view3d_utils import location_3d_to_region_2d
Q=Path(__file__).parent
params=sys.argv[sys.argv.index('--')+1:]
tag,which,when=params[:3]
options=params[3:]
C=bpy.context;P=C.preferences;S=C.scene
P.view.show_splash=False;P.filepaths.use_auto_save_temporary_files=False
P.system.viewport_aa='16'
data=json.loads((Q/(which+'.json')).read_text())
def log(*args): print(' •',*args,flush=True)
def areas():
 w=C.window_manager.windows[0]
 a=max((a for a in w.screen.areas if a.type=='VIEW_3D'),key=lambda a:a.width*a.height)
 reg=next(r for r in a.regions if r.type=='WINDOW')
 return w,a,reg,a.spaces.active
def setup():
 global cam
 w,a,reg,v=areas()
 log('start',bpy.data.filepath,w.width,w.height,reg.width,reg.height,P.system.ui_scale,P.system.pixel_size)
 log([(ar.type,ar.width,ar.height) for ar in w.screen.areas])
 t=float(when)
 S.frame_set(math.floor(t),subframe=t%1)
 for marker in S.timeline_markers:
  marker.camera=None
 S.render.resolution_x=data['w']*3;S.render.resolution_y=data['h']*3;S.render.resolution_percentage=100
 S.render.pixel_aspect_x=S.render.pixel_aspect_y=1
 for ob in S.objects:
  if ob.select_get():ob.select_set(False)
  if ob.type in {'LIGHT','CAMERA','EMPTY','ARMATURE','SPEAKER'}:continue
  if ob.hide_render!=ob.hide_viewport or ob.hide_get():
   ob.hide_viewport=ob.hide_render
   if not ob.hide_render:ob.hide_set(False)
  if ob.type=='VOLUME' or ob.display_type=='BOUNDS' or (ob.type=='MESH' and not ob.visible_camera and not ob.is_instancer):
   ob.hide_set(True)
 lens=bpy.data.cameras.new('Sardenya   /   Passió')
 cam=bpy.data.objects.new('Passió  ·  Carrer de Sardenya',lens)
 S.collection.objects.link(cam)
 par=data['cam']
 cam.location=par[:3];cam.rotation_euler=Matrix(data['basis']).to_euler()
 lens.sensor_fit='AUTO';lens.sensor_width=36.;lens.sensor_height=24.
 lens.lens=36.*par[6]/data['h']
 lens.shift_x=-par[7]/data['h'];lens.shift_y=par[8]/data['h']
 lens.clip_start=1.0 if 'stage' in options else 24.;lens.clip_end=1500
 lens.dof.use_dof=False;lens.dof.focus_distance=63
 S.camera=cam;C.view_layer.objects.active=cam;cam.select_set(True);C.view_layer.update()
 if (Q/'details.py').exists() and 'stage' in options:
  exec(compile((Q/'details.py').read_text(),'details.py','exec'),globals())
 C.view_layer.update()
 v.shading.type='SOLID'
 h=v.shading;h.light='STUDIO';h.color_type='SINGLE';h.studio_light='studio.sl'
 h.single_color=(.77,.751,.715);h.show_specular_highlight=False
 h.show_cavity=True;h.cavity_type='BOTH';h.curvature_ridge_factor=1.25;h.curvature_valley_factor=1.52
 h.cavity_ridge_factor=.69;h.cavity_valley_factor=1.56;h.show_object_outline=False;h.show_shadows=False;h.use_dof=False
 v.clip_start=.04;v.clip_end=30000
 v.show_gizmo=True;v.show_region_ui=False;v.show_region_toolbar=True
 v.overlay.show_overlays=True;v.overlay.show_stats=True;v.overlay.show_text=True
 for name in ('floor','axis_x','axis_y','axis_z','outline_selected','object_origins','object_origins_all','relationship_lines','cursor','extras','bones','motion_paths','annotation','camera_guides'):
  setattr(v.overlay,'show_'+name,False)
 lens.show_passepartout=True;lens.passepartout_alpha=.955
 v.camera=cam;r=v.region_3d;r.view_rotation=cam.matrix_world.to_quaternion()
 r.view_location=cam.matrix_world @ Vector((0,0,-63));r.view_distance=63.
 r.view_perspective='CAMERA'
 if 'plain' in options:
  v.overlay.show_overlays=False;v.show_gizmo=False;v.show_region_toolbar=False
  v.show_region_tool_header=False;v.show_region_hud=False
 if 'stat' in options:
  for m in S.timeline_markers:
   if m.frame==S.frame_current:m.name='Passió'
  targeto=S.objects.get('Relleus de ponent • 000.002')
  if targeto:
   cam.select_set(False);targeto.select_set(True);C.view_layer.objects.active=targeto
   C.view_layer.update()
 target=min(reg.height-150.,(reg.width-150.)*data['h']/data['w'])
 ratio=target/max(reg.width,reg.height)
 r.view_camera_zoom=50.*(2*math.sqrt(ratio)-math.sqrt(2));r.view_camera_offset=(0.,0.)
 if (Q/'light.py').exists() and 'light' in options:
  exec(compile((Q/'light.py').read_text(),'light.py','exec'),dict(globals(),h=h,v=v))
 for ar in w.screen.areas:
  if ar.type=='PROPERTIES':ar.spaces.active.context='OUTPUT'
  if ar.type=='DOPESHEET_EDITOR':
   reg2=next(reg for reg in ar.regions if reg.type=='WINDOW')
   with C.temp_override(window=w,area=ar,region=reg2):
    if bpy.ops.action.view_all.poll():bpy.ops.action.view_all()
  ar.tag_redraw()
 if 'diag' in options:
  inventory=[]
  for ob in S.objects:
   if ob.type not in {'MESH','EMPTY','CURVE'}:continue
   bbox=[ob.matrix_world@Vector(b) for b in ob.bound_box]
   low=[round(min(b[j] for b in bbox),3) for j in range(3)]
   high=[round(max(b[j] for b in bbox),3) for j in range(3)]
   inventory.append([ob.name,ob.users_collection[0].name if ob.users_collection else '',int(ob.visible_get()),low,high,ob.parent.name if ob.parent else '-'])
  (Q/(tag+'-objects.json')).write_text(json.dumps(inventory))
  dg=C.evaluated_depsgraph_get();hits=collections.Counter()
  for x in range(20,data['w'],38):
   for y in range(32,data['h'],46):
    d=cam.matrix_world.to_3x3()@Vector(((x-data['w']/2-par[7])/par[6],(data['h']/2+par[8]-y)/par[6],-1))
    yes,loc,n,idx,o,m=S.ray_cast(dg,cam.location+24*d,d.normalized(),distance=158.)
    if yes:hits[o.name]+=1
  log('hits',hits.most_common(40))
 log('prepared',reg.width,reg.height,len(S.objects),S.statistics(C.view_layer),cam.data.lens)
def corners():
 w,a,reg,v=areas()
 def corner(p):
  pix=location_3d_to_region_2d(reg,v.region_3d,S.camera.matrix_world.normalized() @ p)
  return [reg.x+pix.x,w.height*P.system.pixel_size-reg.y-pix.y] if pix else [-1,-1]
 return [corner(p) for p in S.camera.data.view_frame(scene=S)]
def capture(suffix):
 w,a,reg,v=areas()
 frame=corners()
 log('window',w.width,w.height,'box',frame)
 name=Q/(tag+suffix)
 with C.temp_override(window=w,area=a,region=reg):
  result=bpy.ops.screen.screenshot(filepath=str(name)+'.png',check_existing=False)
 with open(str(name)+'.json','w') as f:
  json.dump({'size':[w.width,w.height],'camera':S.camera.name,'cameraFrame':frame,'basis':data,'meshStats':S.statistics(C.view_layer)},f,indent=2)
 log(result,name)
def step():
 global stage
 try:
  if stage==0:
   setup();stage=1;return 2.45
  if stage==1:
   w,a,reg,v=areas()
   for ar in w.screen.areas:
    if ar.type=='OUTLINER' and 'stat' in options:
     reg2=next(x for x in ar.regions if x.type=='WINDOW')
     with C.temp_override(window=w,area=ar,region=reg2):
      if bpy.ops.outliner.show_active.poll():bpy.ops.outliner.show_active()
     ar.tag_redraw()
    if ar.type=='PROPERTIES':
     try:ar.spaces.active.context='DATA' if 'stat' not in options else 'OBJECT'
     except TypeError:pass
     ar.tag_redraw()
   frame=corners();ratio=(frame[1][1]-frame[0][1])/min(reg.height-150.,(reg.width-150.)*data['h']/data['w'])
   log('zoom',v.region_3d.view_camera_zoom,ratio,frame)
   if abs(ratio-1)>.002:
    v.region_3d.view_camera_zoom=(v.region_3d.view_camera_zoom+70.710678)/math.sqrt(ratio)-70.710678
   v.overlay.show_stats=False;v.overlay.show_stats=True
   for ob in C.selected_objects:
    if ob != C.view_layer.objects.active:ob.select_set(False)
   a.tag_redraw()
   stage=2;return 2.6
  if stage==2:
   w,a,reg,v=areas()
   assert v.region_3d.view_perspective=='CAMERA' and S.camera==cam
   if 'stat' in options or 'plain' in options:
    with C.temp_override(window=w,area=a,region=reg):
     bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP',iterations=2)
   capture('-ui')
   stage=3
   if 'clean' in options:
    v.overlay.show_overlays=False;v.show_gizmo=False;v.show_region_toolbar=False
    v.show_region_tool_header=False;v.show_region_hud=False
    a.tag_redraw();return 2.5
  if stage==3 and 'clean' in options:capture('-clean')
  log('OK');os._exit(0)
 except BaseException:
  traceback.print_exc();sys.stderr.flush();os._exit(1)
stage=0
bpy.app.timers.register(step,first_interval=.7)

