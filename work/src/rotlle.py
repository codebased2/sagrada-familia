"""Guard the exact sequence timing including the leading absolute filenames."""
import bpy,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
arg=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(root/'3d'/(arg[0]+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
ts=next(t for t in bpy.data.materials['Pantalla • reflex'].node_tree.nodes if t.type=='TEX_IMAGE')
im=ts.image;u=ts.image_user
def test():
    s.frame_set(973);s.frame_set(978)
    print('Sequence',im.name,im.source,im.filepath,u.frame_current,u.frame_start,u.frame_duration,u.frame_offset,im.filepath_from_user(image_user=u),bpy.path.abspath(im.filepath_from_user(image_user=u)))
test()
u.frame_offset=963
test()
if len(arg)>1:
    target=root/'3d'/(arg[1]+'.blend')
    assert not target.exists()
    bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True,relative_remap=True)
