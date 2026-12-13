"""Open every contributing set without rendering. Check sources and cameras."""
import bpy,math,json,os,csv,collections,sys
from pathlib import Path
p=Path(__file__).resolve().parents[1]
with (p/'frame-index.csv').open() as f:records=list(csv.DictReader(f))
scenes=collections.defaultdict(list)
for row in records:
 k=row['Scene'];tm=float(row['Animation frame']);n=int(row['Sequence frame'])
 if row['Sequence']=='DX13' and 76<=n<=174:k='CreuX'
 scenes[k].append(tm)
 if row['Other exposure'] in ('EF13','EJ08'):
  x=row['Other exposure']
  k=json.loads((p/'edit'/x/'take.json').read_text())['scene']
  t=json.loads((p/'farm'/(x+'.json')).read_text())[row['Roll frame']][0]
  scenes[k].append(t)
results={}
out=p/'logs'/'source-cameras.json'
for k,frames in scenes.items():
 path=p/'3d'/(k+'.blend')
 assert path.exists()
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 s=bpy.context.scene;D=bpy.data
 missing=[i.name for i in D.images if i.source=='FILE' and i.users and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).is_file()]
 checks=[]
 for t in (frames[0],frames[len(frames)//2],frames[-1]):
  s.frame_set(math.floor(t),subframe=t-math.floor(t))
  cam=s.camera
  assert cam and abs(s.frame_current_final-t)<.001 and cam.data.lens>0,(t,k)
  checks.append([t,cam.name,round(cam.data.lens,2)])
 r=dict(sources=len(frames),objects=len(s.objects),materials=len(D.materials),checked=checks,missing=missing)
 print('OK',k,len(s.objects),len(D.materials),len(missing),flush=True)
 results[k]=r;out.write_text(json.dumps(results,indent=1,ensure_ascii=False))
assert len(scenes)==27 and not any(x['missing'] for x in results.values())
print('Verified all',len(scenes),'scenes',flush=True)
