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

if __name__=='__main__':
    people='tourist-with-camera old-woman-with-cane old-man-with-cane elderly-man-character man-in-winter-coat man-in-winter-jacket woman-in-winter-coat walking-pedestrian-woman walking-pedestrian-man female-office-worker realistic-middle-aged-woman woman-in-sweater man-in-sweater woman-in-casual-clothes man-in-casual-clothes young-man-in-leather-jacket person-in-wheelchair chinese-woman-in-casual-clothes middle-aged-man man-in-bomber-jacket korean-man-in-casual-clothes man-in-denim-jacket'.split()
    with cf.ThreadPoolExecutor(2) as ex:list(ex.map(page,people))
import numpy as np,trimesh as tm
from pathlib import Path
from PIL import Image
import csv,json
P=Path('cast');F=P/'mesh';F.mkdir(exist_ok=True)
rows=[]
for p in sorted(P.glob('*.glb')):
 name=p.stem; npfile=F/(name+'.npz');imfile=F/(name+'.jpg')
 if name not in people:continue
 if not npfile.exists():
  try:
   m=tm.load(p,force='mesh',process=False);v=np.array(m.vertices[:,[0,2,1]],dtype=np.float32)
   v[:,1]*=-1
   v[:,:2]-=(v[:,:2].min(axis=0)+v[:,:2].max(axis=0))/2;v[:,2]-=v[:,2].min()
   t=m.visual.material.baseColorTexture.convert('RGB')
   mx=1536 if (any(k in name for k in ['worker','carpenter','horse','waistcoat','rope','farmer','tailor'])) else 1536
   t.thumbnail((mx,mx),Image.Resampling.LANCZOS);t.save(imfile,quality=95,subsampling=0)
   np.savez_compressed(npfile,v=v.astype('f'),f=np.array(m.faces,dtype='i'),uv=np.array(m.visual.uv,dtype='f'))
   print(name,np.round(np.ptp(v,axis=0),2))
  except Exception as ex:print('ERROR',name,ex);continue
 rows.append([name,'',name.replace('-',' ').title(),'Mint','https://mint.gg/free-3d-models/'+name,'CC0 1.0',p.name,'Source asset. Poses, materials, props and movements are reconstructed.'])

with (P/'additions.csv').open('w') as o:
 w=csv.writer(o);w.writerow(['id','year','title','author','source_url','license','local_file','notes']);w.writerows(rows)

