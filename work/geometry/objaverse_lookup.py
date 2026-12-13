from pathlib import Path
import json,gzip,requests,hashlib
models={}
for k in ['sketchfab','sketchfab2','sketchfab3','sketchfab4','sketchfab5','sketchfab6']:
 f=Path(f'data/{k}.json')
 if not f.exists():continue
 for m in json.loads(f.read_text()).get('results',[]):models[m['uid']]=m
u='https://huggingface.co/datasets/allenai/objaverse/resolve/main/object-paths.json.gz'
f=Path('data/object-paths.json.gz')
if not f.exists():
 r=requests.get(u,timeout=27);print('lookup',r.status_code,len(r.content))
 if not r.ok:exit()
 expected=next(i['lfs']['oid']for i in json.load(open('data/obj.json'))if i['path']=='object-paths.json.gz')
 assert hashlib.sha256(r.content).hexdigest()==expected
 f.write_bytes(r.content)
obj=json.loads(gzip.decompress(f.read_bytes()))
print('objects',len(obj))
txt={}
for uid,m in models.items():
 if uid in obj:
  txt[uid]={'title':m['name'],'user':m['user']['username'],'model':obj[uid],'tags':[g['name']for g in m['tags']],'url':m['viewerUrl'],'license':m.get('license')}
  print(uid[:5],m['name'][:48],m['faceCount'],obj[uid])
Path('data/model_matches.json').write_text(json.dumps(txt,indent=1))
