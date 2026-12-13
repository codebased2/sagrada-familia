"""A light movement of the crowns. Keep the shared data blocks intact for rays and BVH reuse."""
import bpy
import math
from math import sin,cos
from pathlib import Path
def breeze(sc,lo=None,hi=None):
    lo=sc.frame_start if lo is None else lo;hi=sc.frame_end if hi is None else hi
    n=0
    for o in sc.objects:
        if o.type!='MESH' or not o.data.name.startswith(('El Poblet   ·','Xiprer • feixos')):continue
        if o.data.shape_keys:o.shape_key_clear()
        x,y=o.location[:2]
        if abs(x)+abs(y)>178.:continue
        n+=1
        power=.0043 if 'Poblet ' in o.data.name else .00297
        angle=o.rotation_euler.z
        for t in range(lo-3,hi+7,5):
            t0=t-x*.0352-y*.0214
            p=(sin(t0*.3571-.19*x)*.52+sin(.179*t0+1.31)*.28+sin(.099*t0+.562)*.62)*power
            q=sin(.183*t0+.13*x)*power*.341
            o.rotation_euler.x=p*cos(angle)+q*sin(angle)
            o.rotation_euler.y=q*cos(angle)-p*sin(angle)
            for i in range(2):o.keyframe_insert('rotation_euler',index=i,frame=t,group='Marinada')
    print(n,'Moving tree crowns')
if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]/'3d'
    bpy.ops.wm.open_mainfile(filepath=str(root/'AbsisO.blend'),load_ui=False,use_scripts=False)
    s=bpy.context.scene
    breeze(s,186,269)
    s.frame_set(220)
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'AbsisP.blend'),relative_remap=True,compress=True)
def silhouette(sc):
    """Tangent clusters become opaque at the interior of a dense tree.
    Do not drop a ray straight into the skydome after a series of alpha masks."""
    sc.cycles.transparent_max_bounces=12
    for m in bpy.data.materials:
        if not m.name.startswith('Fulla · ') or not m.use_nodes:continue
        nt=m.node_tree
        trans=next((n for n in nt.nodes if n.type=='BSDF_TRANSPARENT'),None)
        if trans is None:continue
        last=trans.outputs[0].links[0].to_node
        mask=last.inputs[0].links[0].from_socket
        p=nt.nodes.new('ShaderNodeLightPath');p.location=(330,-474)
        d=nt.nodes.new('ShaderNodeMath');d.location=(665,-294);d.operation='GREATER_THAN';d.inputs[1].default_value=6.
        nt.links.new(p.outputs['Transparent Depth'],d.inputs[0])
        c=nt.nodes.new('ShaderNodeMath');c.location=(857,-59);c.operation='MAXIMUM'
        nt.links.new(mask,c.inputs[0]);nt.links.new(d.outputs[0],c.inputs[1])
        nt.links.new(c.outputs[0],last.inputs[0])

