from pathlib import Path
from bs4 import BeautifulSoup
import requests,json,concurrent.futures as cf
P=Path('cast')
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
with cf.ThreadPoolExecutor(2) as ex:list(ex.map(page,['construction-worker-character','female-construction-worker','carpenter-character','factory-worker-character','tailor-character','warehouse-worker-character','house-painter-character','street-sweeper-worker','oil-rig-worker']))
