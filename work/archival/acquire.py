from fetch import *
import datetime as dt
from io import BytesIO
from email.utils import parsedate_to_datetime
def combine():
 a={}
 for f in ('historical','decades','years','months','extras','artworks'):
  p=Path('private')/(f+'.json')
  if p.exists():
   for x in json.load(open(p)):
    a[x['id']]={**a.get(x['id'],{}),**x}
 return a
head='109758727 109758732 111385312 123594978 123594916 110930644 39093579 68075684 123595297 50743801 5408038 102265986 9722855 128241853 4249967 139648442 111386371 9779506 18309613 52240382 4249980 129708623 3560968 120563420 109758736 147863383 68583895 68583898 65202795 65202804 65202810 65202819 65202827 97254913 97254911 54376228 547989 547990 129743337 129743339 129743343 129743348 129743364 129743359 114693718 100212591 103828710 44618523 44618738 44618981 44619221 44619313 523499 3090937 28024228 7663400 63545025 19061778 639501 2577771 14656317 1426098 1426126 4157389 16463566 31952308 31952311 10203970 10203908 24321954 10346056 53283102 63991678 63989786 37541976 109758741 109758743 18309684 18309631 25162355 56212869 4249940 4249895 23859017 23859257 27381186 23183372 147888034 109758725 129708621 129708624 129708625 129708626 129708633 129708634 129708622 131967687 8310470 50301433 146394788 4611433 149091893 149091892 149028640 149091895 149091896 149091894 149028639'
def queue():
 pool=combine()
 sel=['W'+v for v in head.split()]
 n=0
 for i in dict.fromkeys(sel+list(pool)):
  if i not in pool:continue
  r=pool[i]
  if 'mdc.csuc.cat' in r.get('Credit','') or r.get('LicenseShortName','').startswith(('GFDL','Attr')):continue
  if not r.get('LicenseShortName','').startswith(('CC','Public domain')):continue
  if n+r['size']>215*1024*1024:continue
  if i not in sel and (r['size']>2000000 or re.search('200[0-9]$',r.get('catalog',''))):continue
  if not Path(r['filename']).suffix.lower() in ('.tif','.tiff','.jpg','.jpeg','.png'):continue
  n+=r['size'];yield r
def main():
 q=list(queue()); print(len(q),'images, bytes =',sum(t['size'] for t in q),flush=True)
 Path('private/queue.json').write_text(json.dumps(q,ensure_ascii=False,indent=1))
 missing=0
 for r in q:
  fid=r['id'];path=Path('files')/(fid+Path(r['filename']).suffix.lower())
  if path.exists() and path.stat().st_size==r['size']:continue
  size=sum(k.stat().st_size for k in Path('.').rglob('*') if k.is_file())
  if size+r['size']>595*1024**2:print('Cap reached',size,flush=True);return
  for attempt in range(3):
   try:
    print(dt.datetime.now(dt.timezone.utc).isoformat(),fid,flush=True)
    resp=requests.get(r['url'],headers=HEAD,timeout=50)
    if resp.status_code==429:
     h=resp.headers.get('Retry-After','900')
     try:wait=int(h)
     except Exception:wait=int(parsedate_to_datetime(h).timestamp()-time.time())
     print('Rate limit',fid,'pause',wait,flush=True);time.sleep(max(wait+20,60));continue
    if resp.status_code in (403,404):print('unavailable',fid,resp.status_code,flush=True);break
    resp.raise_for_status()
    with Image.open(BytesIO(resp.content)) as img:
     assert img.size==(r['width'],r['height'])
     img.verify()
    assert len(resp.content)==r['size']
    path.write_bytes(resp.content)
    print('ok',path,r['size'],flush=True)
    break
   except Exception as e:print('error',fid,e,flush=True);time.sleep(32)
  time.sleep(20)
if __name__=='__main__':main()
