"""An in-memory locations menu. No add-on installation, preferences or startup file changes."""
import sys,os,bpy,subprocess,json,csv,math,re
from functools import lru_cache
from pathlib import Path
from math import log,sqrt
from bpy.props import StringProperty
from mathutils import Vector
W=Path(__file__).resolve().parents[1]
visits=[
 ('CreuX',1291,'2026   ·   Lifting the last piece'),
 ('RamblesU',1371,'Epilogue   ·   Over the Eixample'),
 ('14_Gloria',1389,'Epilogue   ·   Completed exterior'),
 ('EstanyR',1294,'2026   ·   View from the pond'),
 ('09_Dedicacio',909,'2010   ·   Inside the nave'),
 ('RosassaN',992,'2014   ·   Stained glass'),
 ('SerenaM',1094,'2021   ·   The star'),
 ('NausT',775,'1990s   ·   The nave under construction'),
 ('PassioP',695,'1976   ·   Passion façade'),
 ('RoserU',489,'1925   ·   First bell tower'),
 ('MargesE',247,'1892   ·   The apse'),
 ('01_Lloses',31,'1882   ·   The first stone')]
@lru_cache(maxsize=1)
def film_index():
    with (W/'frame-index.csv').open() as f:return list(csv.DictReader(f))
def resolve(k,f):
    if k=='EDIT_FRAME':
        row=film_index()[max(1,min(2880,int(f)))-1]
        return [row['Scene'],row['Animation frame']]
    return [k]
class LLUM_OT_visit(bpy.types.Operator):
    bl_idname='wm.llum_visit'
    bl_label='Open in a new Blender window'
    bl_description='Opens a separate Blender session so this file and any edits stay open'
    location:StringProperty()
    def execute(self,ctx):
        args=resolve(self.location,ctx.scene.frame_current)
        subprocess.Popen(['/bin/zsh',str(W/'finish/visita.command'),*args],cwd=str(W),start_new_session=True)
        return {'FINISHED'}
class LLUM_MT_locations(bpy.types.Menu):
    bl_idname='LLUM_MT_locations'
    bl_label='Casa de Llum'
    def draw(self,ctx):
        if Path(bpy.data.filepath).stem=='Casa_de_Llum':
            number=max(1,min(2880,ctx.scene.frame_current))
            row=film_index()[number-1]
            desc='Open frame %d in 3D   ·   %s'%(number,row['Scene'])
            self.layout.operator('wm.llum_visit',text=desc,icon='SCENE_DATA').location='EDIT_FRAME'
        elif (W.parent/'Casa_de_Llum.blend').exists():
            self.layout.operator('wm.llum_visit',text='Full cut    /    2 min',icon='SEQUENCE').location='Casa_de_Llum'
        self.layout.separator()
        for idx,(stem,t,name) in enumerate(visits):
            if idx in [4,7]:self.layout.separator()
            self.layout.operator('wm.llum_visit',text=name,icon='CAMERA_DATA').location=stem
def menu(self,ctx):
    self.layout.menu('LLUM_MT_locations')
for cls in LLUM_OT_visit,LLUM_MT_locations:bpy.utils.register_class(cls)
bpy.types.TOPBAR_MT_editor_menus.append(menu)
def setup():
    s=bpy.context.scene
    code=Path(bpy.data.filepath).stem
    frame=next((f for k,f,n in visits if k==code),s.frame_current)
    if code=='Casa_de_Llum':
        # Calculate the visible strip and preview extents in the actual window.
        # A headless launch has no display dimensions for a high-DPI monitor.
        if not bpy.app.background:
            for area in bpy.context.screen.areas:
                if area.type!='SEQUENCE_EDITOR':continue
                preview=area.spaces.active.view_type=='PREVIEW'
                region=next((r for r in area.regions if r.type==('PREVIEW' if preview else 'WINDOW')),None)
                if region is None:continue
                with bpy.context.temp_override(area=area,region=region):
                    op=bpy.ops.sequencer.view_all_preview if preview else bpy.ops.sequencer.view_all
                    if op.poll():op()
                area.tag_redraw()
        print('FILM READY',len(film_index()),len(s.sequence_editor.strips),flush=True)
        return None
    if '--' in sys.argv:
        trailing=sys.argv[sys.argv.index('--')+1:]
        if trailing and re.fullmatch(r'[0-9]+(?:\.[0-9]+)?',trailing[0]):frame=float(trailing[0])
    s.frame_set(math.floor(frame),subframe=frame-math.floor(frame))
    bpy.context.view_layer.objects.active=None
    for ob in bpy.context.selected_objects:ob.select_set(False)
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            v=a.spaces.active;r=v.region_3d
            v.shading.type='SOLID';v.shading.color_type='MATERIAL';v.shading.light='STUDIO'
            v.shading.show_cavity=True;v.shading.cavity_type='SCREEN';v.shading.show_specular_highlight=True
            v.overlay.show_overlays=False;v.show_gizmo=False;v.show_region_ui=False;v.show_region_toolbar=False
            v.clip_start=.04;v.clip_end=10000
            if s.camera:
                v.camera=s.camera
                r.view_rotation=s.camera.matrix_world.to_quaternion()
                dist={'CreuV':30.,'CreuX':30.,'RamblesU':224.,'14_Gloria':250.,'09_Dedicacio':26.,'EstanyR':124.}.get(code,max(2.,s.camera.data.dof.focus_distance))
                r.view_location=s.camera.matrix_world @ Vector((0,0,-dist));r.view_distance=dist
                r.view_perspective='CAMERA'
                ratio=min(1.,(a.height-38)/a.width*16./9.)*.965
                r.view_camera_zoom=50.*(2*sqrt(ratio)-sqrt(2));r.view_camera_offset=(0.,0.)
            a.tag_redraw()
    print('VISIT READY',code,frame,len(s.objects),s.camera.name if s.camera else None,flush=True)
    return None
if not bpy.app.background:bpy.app.timers.register(setup,first_interval=.3)
else:setup()
