import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('RoserR')
from common import *
from collections import Counter
sc.frame_set(466)
for ob in sc.objects:
    if not ob.animation_data:continue
    for c in channels(ob):
        if c.data_path=='hide_render':
            times=[int(round(p.co.x)) for p in c.keyframe_points]
            if 469<=times[-1]<=495 or 'gespa' in ob.name or ob.name.startswith('Peus drets i encaixos'):
                coords=[ob.matrix_world@V(pt) for pt in ob.bound_box]
                box=[round(n,2) for n in [sum(p.x for p in coords)/8.,sum(p.y for p in coords)/8.,min(p.z for p in coords),max(p.z for p in coords)]]
                print('ITEM',ob.name,'|',*box,'|',*times)
        if c.data_path=='location' and c.array_index==2 and (ob.name.startswith(('Cota de maniobra','Extrem suspès','Dues caigudes','Grua de pont','Carro dels','Ganxo sense càrrega')) or len(c.keyframe_points)>=60 and c.range()[0]<442<c.range()[1] and c.evaluate(421)>42):
            print('MOVE',ob.name,'|',*(round(c.evaluate(i),2) for i in range(415,466,5)))
for n in sc.node_tree.nodes:
    print('COMPOSITE',n.name,n.type)

