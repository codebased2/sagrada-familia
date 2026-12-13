from catalog import *
from acquire import HEAD, Image, BytesIO, requests, time, urllib, dt
from email.utils import parsedate_to_datetime
import sys
DESCRIPTION='SagradaChronology/1.0 (individual visual-history study of Barcelona; project topic https://commons.wikimedia.org/wiki/Category:Sagrada_Fam%C3%ADlia)'
PRIORITY='123594916 110930644 39093579 95898976 123595297 5408038 102265986 9722855 128241853 2577771 24321954 4157389 1426098 31952308 50743801 4249967 139648442 111386371 9779506 52240382 4249980 18309613 109758736 109758741 109758743 109758725 18309684 120563420 3560968 129708623 147863383 23859568 4249940 4249895 100213206 100240491 65202795 65202804 65202810 65202819 65202827 68583898 68583895 97254913 97254911 50215561 50213912 547989 547990 129743337 129743339 129743343 129743348 129743364 129743359 103828710 44618523 44618738 44618981 44619221 44619313 523499 3090937 28024228 7663400 63545025 19061778 639501 14656317 1426126 16463566 31952311 10203970 10203908 10346056 53283102'.split()
def preferred():
 pool=combine(); hist={r['id']:r for r in commons()}
 ids=list(dict.fromkeys(['W'+id for id in PRIORITY]+[id for id in hist]))
 return [pool[id] for id in ids if id in hist and not hist[id]['local_file'] and not list(Path('files').glob(id+'.*')) and hist[id]['license'].startswith(('CC BY','CC0','Public domain'))]
def session():
 s=requests.Session()
 s.headers.update({'User-Agent':DESCRIPTION})
 return s
def blocked(r):
 if r.status_code in (429,503):
  print('Server requested wait',r.status_code, r.headers.get('Retry-After'),flush=True)
  return True
 return False
def thumbs():
 candidates=[x for x in preferred() if x['size']>3_000_000 or x['filename'].lower().endswith(('.tiff','.tif'))]
 found={}
 for i in range(0,len(candidates),24):
  arr=candidates[i:i+24]
  out=Path('private/thumbnames'+str(i)+'.json')
  if not out.is_file():
   params=dict(action='query',pageids='|'.join(x['id'][1:] for x in arr),prop='imageinfo',iiprop='url|size',iiurlwidth='1600',format='json')
   r=session().get('https://commons.wikimedia.org/w/api.php',params=params,timeout=45)
   if blocked(r):return
   r.raise_for_status()
   out.write_bytes(r.content)
   if i+24<len(candidates):time.sleep(5.0)
  for k,record in json.loads(out.read_bytes())['query']['pages'].items():
   im=record['imageinfo'][0]
   if 'thumburl' in im:found['W'+k]=im
 print(len(found),'thumbnails available')
 Path('private/thumbs.json').write_text(json.dumps(found,indent=1,ensure_ascii=False))
def plan(allowance_mb=113):
 records=preferred();thu=read('thumbs') or {}
 selected=[];current=0
 for row in records:
  id=row['id']
  record=thu.get(id)
  if record and (row['size']>3000000 or row['filename'].lower().endswith(('.tif','.tiff'))):
   u=record['thumburl'].split('?',1)[0]
   w,h=record['thumbwidth'],record['thumbheight'];size=600000
   kind='thumb'
  else:
   u=row['url'].split('?',1)[0]
   w,h=row['width'],row['height'];size=row['size']
   kind='full'
  ext=Path(u).suffix.lower()
  if ext not in ('.jpg','.jpeg','.png','.tif','.tiff'):continue
  if current+size>allowance_mb*1024**2 or size>33000000:continue
  current+=size
  selected.append(dict(id=id,kind=kind,url=u,width=w,height=h,original=row['size'],expected=size,path='files/'+id+ext))
 print('planned',len(selected),round(current/1e6,2),'MB',flush=True)
 return selected
def main():
 s=session()
 candidates=plan()
 receipts=read('receipts') or {}
 for n,task in enumerate(candidates):
  if list(Path('files').glob(task['id']+'.*')):continue
  used=sum(p.stat().st_size for p in Path('.').rglob('*') if p.is_file())
  # The gallery is already built. Leave 29 MB for the final additional previews, contact sheets and proofs.
  if used+task['expected']>592*1024**2:
   print('Space cap',used,flush=True);return
  try:
   print(dt.datetime.now(dt.timezone.utc).isoformat(),n+1,task['id'],task['kind'],flush=True)
   r=s.get(task['url'],timeout=54)
   if blocked(r):return
   if r.status_code in (400,403,404):print('Unavailable',r.status_code,flush=True)
   else:
    r.raise_for_status()
    if task['kind']=='full':assert len(r.content)==task['expected']
    im=Image.open(BytesIO(r.content))
    if task['kind']=='full':assert im.size==(task['width'],task['height']),(im.size,task)
    else:
     assert min(im.size)>120 and abs(im.width/im.height-task['width']/task['height'])<0.04,(im.size,task)
     task['width'],task['height']=im.size
    im.verify()
    Path(task['path']).write_bytes(r.content)
    receipts[task['id']]={**task,'bytes':len(r.content)}
    Path('private/receipts.json').write_text(json.dumps(receipts,indent=1,ensure_ascii=False))
    print('verified',task['id'],len(r.content),flush=True)
  except Exception as e:print('Error',type(e).__name__,str(e)[:140],flush=True)
  if n<len(candidates)-1:time.sleep(18.0)
if __name__=='__main__':
 if '--meta' in sys.argv:thumbs()
 if '--check' in sys.argv:
  p=plan();print(collections.Counter(q['kind'] for q in p),p[:4])
 if '--go' in sys.argv:main()
