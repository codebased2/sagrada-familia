import bpy,sys,collections,json
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
root=Path(__file__).absolute().parents[1]
def motion(o):
 if not o.animation_data or not o.animation_data.action:return []
 return [c for lay in o.animation_data.action.layers for strip in lay.strips for cb in strip.channelbags for c in cb.fcurves if c.data_path=='hide_render']
def keys(o):return [(round(x.co.x,3),int(x.co.y)) for c in motion(o) for x in c.keyframe_points]
data={}
for o in s.objects:
 k=keys(o)
 if not k or all(f<1250 or f>=1314 for f,v in k):continue
 data[o.name]=[k,[round(x,3) for x in o.location],o.parent.name if o.parent else '',[c.name for c in o.users_collection],len(o.data.vertices) if o.type=='MESH' else 0]
print('Vis',len(data))
for when in [1268,1286]:
 print(when,collections.Counter(v[3][0] for k,v in data.items() if any(abs(f-when)<.6 and a==0 for f,a in v[0])))
for name,o in data.items():
 if name.startswith(('Passera • ','Guia • ','Bastida • nivell 15','Amarra • ','Muntador 01','Muntador 25','Elevació','Aparell • ')):print(name,o)
(root/'qa/type5'/(Path(bpy.data.filepath).stem+'-list.json')).write_text(json.dumps(data,ensure_ascii=False,indent=1))
print('done')
