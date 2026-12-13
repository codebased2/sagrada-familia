import os,sys,json,bpy
from pathlib import Path
from collections import Counter,defaultdict
from mathutils import Vector
entry=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(entry/'3d/EstelS.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
pts=json.loads((entry/'farm/DS11.json').read_text())
def box(o):
 if o.type!='MESH':return ''
 coords=[o.matrix_world@Vector(v) for v in o.bound_box]
 xyz=[(min(v[i] for v in coords),max(v[i] for v in coords)) for i in range(3)]
 return ' '.join('%.1f:%.1f'%t for t in xyz)
def name(o):return o.name+' '+('parent:'+o.parent.name if o.parent else '')
for n in [17,18,98,103,104,105,108,114,122,168,190,205,218]:
 t=pts[str(n)][0];previous=pts[str(n-1)][0]
 d=defaultdict(list)
 sc.frame_set(int(t),subframe=t-int(t))
 for o in sc.objects:
    a=o.animation_data
    if not a or not a.action:continue
    for c in a.action.fcurves:
        if c.data_path=='hide_render' and c.evaluate(t)!=c.evaluate(previous):
            d[('IN ' if c.evaluate(previous) else 'OUT ')+o.name.split('.')[0]].append(o)
 if d:
    print('#',n,t,len(d))
    for k,v in sorted(d.items(),key=lambda x:-len(x[1]))[:20]:
        print('OBJ',k,len(v),v[0].name,box(v[0]))
 if n==190:
    for o in sc.objects:
        if o.name.startswith(('Muntador 211','Muntador 213','Fust •','Cinta • coro','Coronament • guia','Cadenes de','Llums de les cases','Fanals i punts','Carrer dels','Corona • punta 01','Bastida • trencadís.002')):
            print('FIND',name(o),box(o))
print('Lamps',Counter(o.data.name for o in sc.objects if o.type=='LIGHT').most_common(15))
print('World',[(n.label,n.name,n.type)for n in sc.world.node_tree.nodes if n.label or n.type in ['VALUE','MAPPING']])
