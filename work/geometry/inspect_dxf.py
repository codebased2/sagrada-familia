from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
src=Path('models/505726/la_sagrada_familia.dxf')
def entities():
 if not src.exists():
  import subprocess
  subprocess.run(['dwg2dxf','-o',str(src),str(src.with_suffix('.dwg'))],check=True)
 with src.open(errors='replace')as f:
  ent={}
  for c,v in zip(f,f):
   key=c.strip();val=v.strip()
   if key=='0':
    if '0' in ent: yield ent
    ent={}
   ent[key]=val
def coords(r,idx=0):return [float(r.get(str(i+idx),0))for i in (10,20,30)]
def inspect():
 now='main'; blocks=defaultdict(Counter); layers=defaultdict(Counter); ins=defaultdict(list); pts=defaultdict(list)
 for r in entities():
  t=r['0']
  if t=='BLOCK':now=r.get('2')
  if t=='ENDBLK':now='main'
  if t in ('3DFACE','POLYLINE','LINE','VERTEX','INSERT','ARC','ELLIPSE','CIRCLE'):
   blocks[now][t]+=1;layers[r.get('8')][t]+=1;pts[now].append(coords(r))
   if t=='INSERT':
    ins[(now,r.get('2'))].append((coords(r),r.get('50'),r.get('41'),r.get('42'),r.get('43')))
 for k,v in blocks.items():
  pts0=np.array(pts[k]);print(k,dict(v),np.round(pts0.min(axis=0),3),np.round(pts0.max(axis=0),3))
 for k,v in layers.items():print(k,dict(v))
 for k,v in ins.items():print(k,len(v),v[:2])
if __name__=='__main__':inspect()
