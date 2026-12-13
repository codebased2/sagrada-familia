import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('RamblesQ')
from common import *
from collections import Counter
objs=Counter()
for o in sc.objects:
    if o.type not in ['MESH','EMPTY'] or not o.animation_data:continue
    selected=[c for c in channels(o) if 1358.0<=c.range()[1]<=1383.]
    if not selected:continue
    c=o.users_collection[0].name if o.users_collection else 'none'
    objs[c]+=1
    if objs[c]<=3:print('SAMPLE',c,'|',o.name,'|',[(f.data_path,tuple(round(x,2) for x in f.range())) for f in selected][:4])
print('GROUPS',objs)

