"""Study existing stage circuits before resetting the switches."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile(common.option('from','14_Gloria'))
from common import *
sc.frame_set(1374)
for o in sc.objects:
    if o.name.startswith(('Fanals i','Llums de les cases','Llums del','Eixample •','Cruïlla de nit','Fanals de l’Eixample')) and (o.type=='MESH' or '.' not in o.name):
        print('CIRCUIT',o.name,o.hide_render,o.type,[(c.data_path,[(round(t.co.x,1),round(t.co.y,2)) for t in c.keyframe_points])for c in channels(o)] if o.animation_data else '-')
for d in list(D.lights)+[m.node_tree for m in D.materials if m.use_nodes]+[sc.node_tree]:
    if not d or not d.animation_data or not d.animation_data.action:continue
    for c in channels(d):
        if 'energy' in c.data_path or 'default_value' in c.data_path:
            pts=[(round(t.co.x,2),round(t.co.y,4))for t in c.keyframe_points if 1350<=t.co.x<1406]
            if pts and (max(p[1]for p in pts)>.001):
                print('CONTROL',d.name,c.data_path,c.array_index,pts)
print('MATERIALS',[m.name for m in D.materials if any(k in m.name for k in ('domèst','Òptica','Aparador'))])
print('ROAD',len([o for o in sc.objects if o.name.startswith(('Fanals de l’Eixample','Cruïlla de nit'))]))
print('KEYS',[(o.name,o.type) for o in D.objects if o.type=='LIGHT' and not '.' in o.name][:64])
