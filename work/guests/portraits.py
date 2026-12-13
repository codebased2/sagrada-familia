from pathlib import Path
from bs4 import BeautifulSoup
import requests,json,concurrent.futures as cf
P=Path('guests/portraits')
def page(name):
 u='https://mint.gg/free-3d-models/'+name
 p=P/(name+'.html')
 try:
  if not p.exists():
   r=requests.get(u,timeout=20);r.raise_for_status();p.write_bytes(r.content)
  soup=BeautifulSoup(p.read_bytes(),'html.parser')
  a=next(a['href'] for a in soup.find_all('a',href=True) if '/download/'+name in a['href'])
  if 'CC0' not in soup.get_text():return
  path=P/(name+'.glb')
  if not path.exists():
   r=requests.get(requests.compat.urljoin(u,a),timeout=45);r.raise_for_status()
   if r.content[:4]!=b'glTF': print(name,r.status_code,r.headers.get('content-type'),flush=True);return
   path.write_bytes(r.content)
  b=path.read_bytes();m=json.loads(b[20:20+int.from_bytes(b[12:16],'little')])
  print(name,len(b)//1024,list(m.keys())[:12],len(m['meshes']),len(m.get('skins',[])),len(m.get('animations',[])),flush=True)
 except Exception as e:print(name,e,flush=True)

labels=['bearded-man-head','european-man-head','middle-aged-man-head','old-man-head','young-man-head','latin-american-man-head','bald-male-head']
with cf.ThreadPoolExecutor(2) as ex:list(ex.map(page,labels))
import numpy as np,trimesh as tm
from PIL import Image
import csv
base=Path('cast/mesh')
with (P/'credits.csv').open('w') as f:
 w=csv.writer(f)
 w.writerow(['name','author','source_url','license','usage'])
 for name in labels:
  if not (P/(name+'.glb')).exists():continue
  path=P/(name+'.glb');m=tm.load(path,force='mesh',process=False)
  v=np.array(m.vertices[:,[0,2,1]],dtype=np.float32)
  v[:,1]*=-1
  v[:,:2]-=(v[:,:2].min(axis=0)+v[:,:2].max(axis=0))/2;v[:,2]-=v[:,2].min()
  data=path.read_bytes()
  n=int.from_bytes(data[12:16],'little')
  meta=json.loads(data[20:20+n]); buf=meta['bufferViews'][meta['images'][0]['bufferView']]
  off=28+n+buf.get('byteOffset',0)
  (base/(name+'.jpg')).write_bytes(data[off:off+buf['byteLength']])
  np.savez_compressed(base/(name+'.npz'),v=v.astype('f'),f=np.array(m.faces,dtype='i'),uv=np.array(m.visual.uv,dtype='f'))
  w.writerow([name,'Mint','https://mint.gg/free-3d-models/'+name,'CC0 1.0','Source for animated work crew. Remeshed and re-rigged.'])
  print(name,np.ptp(v,0),Image.open(base/(name+'.jpg')).size,flush=True)
