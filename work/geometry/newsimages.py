from pathlib import Path
from urllib.parse import urljoin
import json,re,requests,concurrent.futures as cf,io
from PIL import Image,ImageOps,ImageDraw,ImageFont
ids=json.load(open('data/reports.json'))
def job(arg):
 key,url=arg
 if not (p:=Path('data/church/'+key+'.json')).exists():return
 for j,rec in enumerate(json.load(open(p))):
  if 'LogoS' in rec['url'] or j>0 and key!='mary2' and not 'img_id=' in rec['url']:continue
  if key=='mary2' and (j<1 or j>18):continue
  k=key if not j else key+'_'+str(j)
  op=Path('refs/details')/(k+'.jpg')
  if op.exists():continue
  try:
   r=requests.get(rec['url'],timeout=25)
   if not r.ok: print(k,r.status_code);continue
   im=Image.open(io.BytesIO(r.content));print(k,im.size)
   if im.width<220:continue
   if im.format=='JPEG':op.write_bytes(r.content)
   else:im.convert('RGB').save(op,'JPEG',quality=98)
  except Exception as exc:print(k,type(exc))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as p:list(p.map(job,ids.items()))
