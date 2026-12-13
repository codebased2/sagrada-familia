"""Load one of our self-contained Blender takes for lighting, rig or lens changes."""
import sys,os,bpy
sys.path.insert(0,os.path.dirname(__file__))
import common
def openfile(take):
    old=common.sc
    bpy.ops.wm.open_mainfile(filepath=str(common.BASE/'3d'/(take+'.blend')),load_ui=False,use_scripts=False)
    for name in list(sys.modules):
        mod=sys.modules[name]
        if mod and getattr(mod,"__dict__",{}).get('sc') is old:mod.sc=bpy.context.scene
    common.group.cache_clear()
    common.device()
def clear_cameras(a,b):
    marks=common.sc.timeline_markers
    for m in list(marks):
        if a<=m.frame<=b and m.camera:
            marks.remove(m)
