"""Package only the upper nave and camera after tilt. No imported portrait rig.
The finished frames of the shutter and the start of the tilt stay in the edit."""
from pathlib import Path
import bpy,sys,json
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(root/'3d/10_Vitralls.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
mask=['30017','vivian','/scans/','la fotografia','un record de la nau']
def match(s):
    return any(x in s.lower() for x in mask)
for c in bpy.data.collections:
    if 'fotog' in c.name.lower(): print('Found',c.name,len(c.all_objects))
targets=set()
for o in sc.objects:
    if any(match(c.name) for c in o.users_collection) or match(o.name):
        targets.update([o,*o.children_recursive])
print('Set cleared',[o.name for o in targets])
assert len(targets)>0
for o in targets:
    bpy.data.objects.remove(o,do_unlink=True)
for col in (bpy.data.collections,bpy.data.materials,bpy.data.images,bpy.data.actions,bpy.data.armatures,bpy.data.meshes,bpy.data.texts):
    for item in col:
        if isinstance(item,bpy.types.Text) or match(item.name) or match(getattr(item,'filepath','')):
            print('stripped',item.name,item.users);col.remove(item,do_unlink=True)
for o in bpy.data.objects:
    if o.data and o.type=='ARMATURE':print('After',o.name)
bpy.data.orphans_purge(do_recursive=True)
assert not any(match(i.name) or match(i.filepath) for i in bpy.data.images)
assert sc.camera and len(sc.objects)>100
for i in bpy.data.images:
    if i.packed_file:print('Packed',i.name)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'3d/RosassaN.blend'),compress=True,check_existing=False)

