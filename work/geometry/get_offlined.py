import requests,json, pathlib
from pathlib import Path
m='OfflinedLandmarks3D'
f=json.load(open('data/'+m+'_tree.json'))
url='https://raw.githubusercontent.com/'+f['url'].split('/repos/')[1].split('/git/trees')[0]+'/'+f['sha']+'/'
out=Path('models/Offlined')
out.mkdir(exist_ok=True)
for x in f['tree']:
 if 'models/Q48435/' in x['path'] and x['path'].endswith(('.glb','meta.json','preview.jpg')):
  print(x['path'],x['size'])
  r=requests.get(url+x['path'],timeout=60);r.raise_for_status();assert len(r.content)==x['size'];(out/Path(x['path']).name).write_bytes(r.content)
