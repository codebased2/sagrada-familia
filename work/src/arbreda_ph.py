import requests,hashlib,csv,json,concurrent.futures as cf
from pathlib import Path
from urllib.parse import unquote
P=Path('surf'); data=json.loads((P/'models.json').read_bytes())
names=['tree_small_02','jacaranda_tree','shrub_01','shrub_02','shrub_03','wooden_bucket_02','wine_barrel_01','stone_01','sand_rocks_small_01','namaqualand_stones_01','rock_07','dead_tree_trunk_02']
def get(u):
 r=requests.get(u,headers={'User-Agent':'SagradaReconstruction/1.0 (local Blender study)'},timeout=105);r.raise_for_status();return r.content
def save(d,p):
 if p.exists():return
 p.parent.mkdir(parents=True,exist_ok=True)
 b=get(d['url'])
 if d.get('md5'):assert hashlib.md5(b).hexdigest()==d['md5']
 p.write_bytes(b)
def fetch(k):
 try:
  file=P/(k+'.json')
  if not file.exists():file.write_bytes(get('https://api.polyhaven.com/files/'+k))
  data=json.loads(file.read_bytes())['gltf']['1k']['gltf']
  folder=P/k
  if sum(v.get('size',0) for v in data['include'].values())>310000000: print('large',k);return
  save(data,folder/(k+'.gltf'))
  for rel,sub in data['include'].items():
   if '..' in rel or rel.startswith('/'):continue
   save(sub,folder/rel)
  print('OK',k,flush=True)
 except Exception as e: print(k,repr(e),flush=True)
with cf.ThreadPoolExecutor(2) as pool: list(pool.map(fetch,names))
with (P/'props_large.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','year','title','author','source_url','license','local_file','notes'])
 for k in names:
  if (P/k).is_dir():w.writerow([k,'',data[k]['name'],', '.join(data[k]['authors']),'https://polyhaven.com/a/'+k,'CC0 1.0',k,'3D source asset'])
