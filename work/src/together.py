"""Combine radiance before the guided noise estimate including silhouettes."""
import bpy,sys
from pathlib import Path
def combined(scene):
    t=scene.node_tree
    dn=next(k for k in t.nodes if k.type=='DENOISE')
    aa=next(k for k in t.nodes if k.type=='SETALPHA')
    original=dn.inputs['Image'].links[0].from_socket
    before=[l.to_socket for l in dn.outputs[0].links]
    after=[l.to_socket for l in aa.outputs[0].links]
    for j in before:t.links.new(original,j)
    for j in after:t.links.new(dn.outputs[0],j)
    t.links.new(aa.outputs[0],dn.inputs['Image'])
    dn.location=(998,692)
    print('Denoising the assembled light including the sky. Links',len(before),len(after),flush=True)
if __name__=='__main__':
    p=Path(__file__).resolve().parents[1]/'3d'
    a,b=sys.argv[sys.argv.index('--')+1:][:2]
    bpy.ops.wm.open_mainfile(filepath=str(p/(a+'.blend')),load_ui=False,use_scripts=False)
    combined(bpy.context.scene)
    assert not (p/(b+'.blend')).exists()
    bpy.ops.wm.save_as_mainfile(filepath=str(p/(b+'.blend')),compress=True,relative_remap=True)
