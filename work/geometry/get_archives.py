import requests, json, hashlib, zipfile, re, concurrent.futures as cf
from pathlib import Path
from urllib.parse import quote
def archive(i):
 x=json.load(open('data/'+str(i)+'.json')); md=x['metadata']
 file=next(f for f in x['files'] if f['name'].endswith('.zip'))
 url='https://archive.org/download/thingiverse-'+str(i)+'/'+quote(file['name'])
 out=Path('models')/str(i); out.mkdir(exist_ok=True)
 pk=Path('sources')/(str(i)+'.zip')
 if not pk.exists():
  r=requests.get(url,timeout=90)
  if r.status_code!=200 or not r.content.startswith(b'PK'): print(i,r.status_code,len(r.content),r.content[:70]);return
  pk.write_bytes(r.content)
 content=pk.read_bytes()
 assert len(content)==int(file['size']) and hashlib.sha1(content).hexdigest()==file['sha1'], i
 with zipfile.ZipFile(pk) as z:
  assert sum(f.file_size for f in z.infolist()) < 255e6
  names=[]
  for f in z.infolist():
   if not f.filename.lower().endswith(('.dwg','.stl','.obj','.mtl','.3mf','.png','.jpg','.txt','.jpeg','.md','.pdf','.dxf')):continue
   if i==3894430 and f.filename.startswith("images/"):continue
   p=Path(f.filename)
   (out/p.name).write_bytes(z.read(f));names.append(p.name)
  print(i,len(names),names[:15])
 (out/'reference.json').write_text(json.dumps({k:md[k] for k in ['title','creator','date','licenseurl','description','identifier'] if k in md}|{'url':url,'sha1':file['sha1']},indent=1,ensure_ascii=False))
def readme(m):
 f=json.load(open('data/'+m+'_tree.json'))
 url='https://raw.githubusercontent.com/'+f['url'].split('/repos/')[1].split('/git/trees')[0]+'/'+f['sha']+'/'
 for x in f['tree']:
  if x['path'].lower() in ['license','readme.md','license.md','credits.md','attribution.md','sources.md'] or ('sagrada' in x['path'].lower() and x['path'].endswith('.glb')):
   r=requests.get(url+x['path'],timeout=70)
   if not r.ok: print(r.status_code,m,x['path']);continue
   if x['path'].endswith('.glb'):
    assert r.content[:4]==b'glTF';Path('models/'+Path(x['path']).name).write_bytes(r.content);continue
   Path('data/'+m+'_'+x['path'].replace('/','_')).write_bytes(r.content)
   print(m,x['path'],re.findall('.{0,80}(?:sagrada|licen[cs]e|CC-BY|credits).{0,180}',r.text,re.I)[:10])
with cf.ThreadPoolExecutor(3) as p:
 tasks=[p.submit(readme,m) for m in ['3dmodelsosm','monuments_kendzi3D','OfflinedLandmarks3D']]+[p.submit(archive,i)for i in [3894430,505726,2320260,3619249,3143672,5726984,4529197,1101544]]
 for t in cf.as_completed(tasks):
  if e:=t.exception():print('ERROR',repr(e))
