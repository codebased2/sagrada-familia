import requests,hashlib,json,csv,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
P=Path('surf'); M={**json.loads((P/'textures.json').read_text()),**json.loads((P/'hdris.json').read_text())}
targets={'qwantani_sunrise_puresky':'4k','kloofendal_38d_partly_cloudy_puresky':'8k','qwantani_late_afternoon_puresky':'8k','qwantani_dusk_1_puresky':'4k','kloofendal_misty_morning_puresky':'4k','qwantani_dawn_puresky':'4k','old_sandstone_02':'4k','sandstone_cracks':'2k','sandstone_blocks_05':'2k','white_sandstone_blocks_02':'2k','large_sandstone_blocks':'2k','church_bricks_03':'2k','rock_face_03':'2k','granite_wall':'2k','marble_01':'2k','granite_tile':'2k','clay_plaster':'2k','grey_plaster_02':'2k','excavated_soil_wall':'2k','dry_ground_rocks':'4k','dirt_aerial_03':'2k','gravel_ground_01':'2k','medieval_wood':'2k','weathered_brown_planks':'2k','brick_wall_001':'2k','asphalt_03':'2k','brick_pavement':'2k','aerial_grass_rock':'2k','rusty_metal':'2k'}
def get(u):
 r=requests.get(u,headers={'User-Agent':'SagradaReconstruction/1.0 (local non-commercial Blender study)'},timeout=100)
 r.raise_for_status();return r
def fetch(k):
 if k not in M:print('unknown',k);return
 try:
  j=P/(k+'.json')
  if not j.exists():j.write_bytes(get('https://api.polyhaven.com/files/'+k).content)
  d=json.loads(j.read_text()); sz=targets[k]
  for ch in (['hdri'] if 'hdri' in d else ['Diffuse','Rough','Displacement']):
   if ch not in d:continue
   ishd=ch=='hdri'; ext='hdr' if ishd else 'jpg'
   inf=d[ch][sz if ch!='Rough' else '1k'].get(ext)
   if inf is None: continue
   f=P/(k+('' if ishd else '_'+ch)+'.'+ext)
   if not f.exists():
    blob=get(inf['url']).content
    assert hashlib.md5(blob).hexdigest()==inf['md5'],k
    f.write_bytes(blob)
   print(f.name, f.stat().st_size//1024,flush=True)
 except Exception as e: print(k,repr(e),flush=True)
with ThreadPoolExecutor(3) as pool: list(pool.map(fetch,targets))
with (P/'index.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','year','title','author','source_url','license','local_file','notes'])
 for k,s in targets.items():
  if k in M and any(P.glob(k+'*.jpg')) or (P/(k+'.hdr')).exists():
   d=M[k];w.writerow([k,time.gmtime(d['date_published']).tm_year,d['name'],', '.join(d['authors']),'https://polyhaven.com/a/'+k,'CC0 1.0',k,s])
