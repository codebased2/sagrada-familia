from pathlib import Path
from datetime import datetime,timezone,timedelta
import json,csv
import numpy as np
root=Path('models/ICGC')
origin=[2.1743496,41.4035891]
meta=[json.loads(f.read_text()) for f in sorted(root.glob('*.json')) if f.stem.isdigit()]
ds=[np.load(root/(m['id']+'.npz'))for m in meta]
values={k:np.concatenate([d[k] for d in ds])for k in ds[0].keys()}
x,y,z,gps,c,R,I,rgb=[values[k] for k in ['x','y','z','gps','classification','returns','intensity','color']]
def ts(g):
 # LAS adjusted standard GPS seconds, 18 elapsed leap seconds from GPS start to acquisition
 t=1e9+float(g)-18
 return (datetime(1980,1,6,tzinfo=timezone.utc)+timedelta(seconds=t)).isoformat(timespec='seconds')
ground=c==2
if ground.sum()<300:ground=(np.abs(x)>61)|(np.abs(y)>61)
a=np.column_stack([x[ground],y[ground],np.ones(ground.sum())])
b=z[ground];good=np.ones(len(b),bool)
for i in range(5):
 s=np.linalg.lstsq(a[good],b[good],rcond=None)[0]
 err=a@s-b
 good=np.abs(err)<max(0.4,2.5*np.median(abs(err)))
z0=s[-1];h=z-z0
usable=~np.isin(c,[7,18])&(h>-6)&(h<190)
def data_summary():
 print('block',len(x),'time',ts(gps.min()),ts(gps.max()),'gaps',np.sum(np.diff(np.sort(gps))>4000))
 print('color stats',np.percentile(rgb,[5,25,95,100],axis=0).tolist())
 print('classes',{int(k):int(n) for k,n in zip(*np.unique(c,return_counts=True))})
 print('ground',s,'n',int(good.sum()),'median abs err',np.median(abs(err)))
 print('highest points',np.round(np.stack([x,y,h,c],axis=1)[np.argsort(h)[-5:]],1))
 print('perimeter median grounds',*[np.round(np.percentile(z[ground&cond],[15,50,85]),2)for cond in [x>55,x<-55,y>55,y<-55]if np.any(ground&cond)])
def rings():
 rows=json.load(open('data/plan.json'))['shapes']
 for k,row in rows.items():
  if k.startswith('Torre de ')or k in ('Sagristia Oest','Escoles de la Sagrada Família'):
   cx,cy=row['centroid']
   r=3.5 if not('Mare' in k or 'Jesús' in k)else 9
   m=((x-cx)**2+(y-cy)**2<r**2)&usable
   if m.sum()<10:continue
   inds=np.where(m)[0];n=np.argmax(h[m]);v=inds[n]
   p=np.percentile(h[m],[5,50,90,99,99.8,100])
   print(k.ljust(27),m.sum(),np.round(p,2),np.round([x[v],y[v]],2))
if __name__=='__main__':data_summary();rings()
