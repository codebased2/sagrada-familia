"""Sample surface candidate location for the hairline and fine edges."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from vivian import *
things,rig,ms=loadrig()
bpy.context.view_layer.update()
me=next(o for o in ms if o.name.startswith('Vivian_geo'))
print(me.matrix_world,rig.matrix_world,rig.pose.bones['Head'].matrix)
print('rests',me.data.vertices[0].co,{b.name:(rig.matrix_world@b.matrix).translation for b in rig.pose.bones if b.name in ('Head','Neck')})
vs=np.array([me.matrix_world@v.co for v in me.data.vertices])
indexes=np.array([l.vertex_index for l in me.data.loops])
uv=np.array([p.uv for p in me.data.uv_layers.active.data])
nr=np.array([me.matrix_world.to_3x3().inverted().transposed()@v.normal for v in me.data.vertices])
nr/=np.linalg.norm(nr,axis=1)[:,None]
np.savez_compressed(BASE/'qa/interior/perfil.npz',vs=vs,uv=uv,nr=nr,ix=indexes)
for z in np.arange(1.52,1.84,.02):
 v=vs[abs(vs[:,2]-z)<=.01]
 if len(v):print("%.3f"%z,len(v),np.round(v.min(axis=0),3),np.round(v.max(axis=0),3))
