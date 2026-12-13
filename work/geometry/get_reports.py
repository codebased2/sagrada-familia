from pathlib import Path
import pymupdf as pm, io, json, requests
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
d=Path('refs/reports');d.mkdir(exist_ok=True)
def collect(e):
 name,url=e;n=name[-4:];pd=Path('sources/Report'+n+'.pdf')
 if not pd.exists():
  r=requests.get(url,timeout=60)
  if not r.content.startswith(b'%PDF'):print('Error',n,r.status_code);return
  pd.write_bytes(r.content)
 doc=pm.open(pd)
 print(name,len(doc),pd.stat().st_size)
 for p in doc:
  for j,im in enumerate(p.get_images()):
   if im[2]<320 or im[3]<320:continue
   x=doc.extract_image(im[0]);img=Image.open(io.BytesIO(x['image']));img.convert('RGB').save(d/(f'R{n}-{p.number+1}-{j}.jpg'),quality=96)
with ThreadPoolExecutor(2)as jobs:list(jobs.map(collect,json.load(open('data/reports_annual.json'))))
