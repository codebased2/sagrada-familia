"""Run after gallery.py --all. Verify local assets, preview permission, URLs, and video health."""
from catalog import fields,type_of,read
from gallery import permitted,copy_kind
from collections import Counter,defaultdict
from urllib.parse import urlsplit
import json,csv,re,hashlib,sys,subprocess
from pathlib import Path
from PIL import Image
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def csvread(f):
 with open(f,encoding='utf-8',newline='') as h:return list(csv.DictReader(h))
def audit():
 rows=csvread('index.csv');extras=csvread('further-sources.csv')
 assert len(rows+extras)==len({r['id'] for r in rows+extras})
 public_ids={r['id'] for r in rows if permitted(r)}
 hist=Counter(r['source_url'] for r in rows+extras)
 assert max(hist.values())==1,[u for u,n in hist.items() if n>1]
 checks=csvread('inventory.csv')
 held={r['id']:r for r in rows if r['local_file']}
 assert set(held)=={x['id'] for x in checks}
 for r in rows+extras:
  assert list(r.keys())==fields
  assert all(r[k].strip() for k in fields if k!='local_file'),r['id']
  assert not any(v.startswith(('-', '=', '+', '@','\t','\n','\r')) for v in r.values()),r['id']
  u=urlsplit(r['source_url'])
  assert u.scheme=='https' and u.hostname and not u.username
  assert '<' not in r['source_url']
  if r['local_file']:
   p=Path(r['local_file'])
   assert not p.is_absolute() and '..' not in p.parts and p.parts[0] in ('research','files')
   assert p.is_file() and p.stat().st_size
 sums=defaultdict(list)
 videos=[]
 receipts=read('receipts')
 for obj in checks:
  r=held[obj['id']]
  p=Path(obj['local_file'])
  assert r['local_file']==obj['local_file']
  assert obj['copy_type']==copy_kind(r,receipts)
  if r['id'] in receipts:
   doc=receipts[r['id']]
   assert int(obj['width'])==doc['width'] and int(obj['height'])==doc['height']
   assert int(obj['bytes'])==doc['bytes']
  assert p.stat().st_size==int(obj['bytes'])
  sha=digest(p);assert sha==obj['sha256']
  sums[sha].append(r['id'])
  if type_of(r)=='Film':
   details=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,width,height,duration,avg_frame_rate','-of','json',str(p)]))['streams'][0]
   assert details['width']>0 and float(details['duration'])>0
   videos.append({'id':r['id'],**details})
  elif type_of(r) in ('Engineering studies','Research guides'):
   info=subprocess.check_output(['pdfinfo',str(p)]).decode('utf8','replace');assert re.search(r'Pages:\s+[1-9]',info)
  else:
   with Image.open(p) as i:assert [i.width,i.height]==[int(obj['width']),int(obj['height'])];i.verify()
  assert (obj['preview_in_gallery']=='yes')==(r['id'] in public_ids)
 html=Path('gallery.html').read_text()
 def read_data(k):
  return json.loads(html.split('<script id="'+k+'" type="application/json">')[1].split('</script>')[0])
 records=read_data('records-data')
 extra=read_data('extra-data')
 assert len(records)==len(rows) and len(extra)==len(extras)
 for r,row in zip(records+extra,rows+extras):
  for k in fields:
   if k!='local_file':assert r[k]==row[k],(k,row['id'])
  assert 'local_file' not in r
 previews=read_data('previews');assert set(previews)==public_ids
 story=read_data('story-data');assert set(story)<=public_ids
 for r in records:
  if r['id'] in public_ids and r['license'].startswith('CC'):assert r['terms'].startswith('https://creativecommons.org/'),r['id']
 assert 'file:///' not in html and '/Users/' not in html
 assert html.count('<article class="age">')==15
 assert html.count('<article class="after">')==3
 controls=read_data('alignment-data')
 assert controls['control_count']==20 and controls['leave_one_out_rms_m']<4
 assert controls['csv']==Path('map-controls.csv').read_text()
 assert set(re.findall(r'data-record="([^"]+)"',html))<=set(r['id'] for r in rows)
 for a,b in re.findall(r'href="#aerial/(\d*)/(\d*)"',html):
  allowed={'1933'}|{r['year'] for r in rows if type_of(r)=='Aerial surveys'}
  assert a in allowed and b in allowed
 if '--final' in sys.argv:
  assert not any('Source link only.' in r['notes'] for r in rows if r['local_file'])
  assert all(r['local_file'] for r in rows if r['id'].startswith(('W','SF')))
 excl=[str(p) for folder in ('research','files') for p in Path(folder).iterdir() if p.is_file() and str(p) not in set(r['local_file'] for r in rows)]
 if '--final' in sys.argv:assert not excl,excl
 mb=sum(p.stat().st_size for p in Path('.').rglob('*') if p.is_file())/1e6
 assert mb<650,mb
 stats=dict(copy_types=dict(Counter(obj['copy_type'] for obj in checks)),records=len(rows),further_links=len(extras),local_files=len(held),file_hashes=len(sums),repeated_assets=[s for s in sums.values() if len(s)>1],previews=len(previews),highlights=len(story),categories=dict(Counter(type_of(r) for r in rows)),local_categories=dict(Counter(type_of(r) for r in held.values())),aerial_years=[r['year'] for r in rows if type_of(r)=='Aerial surveys'],linked_footage=sum(1 for r in rows if type_of(r)=='Film' and not r['local_file']),local_video_checks=videos,unreferenced_files=excl,contact_sheets=len(list(Path('sheets').glob('*.jpg'))),standalone_bytes=Path('gallery.html').stat().st_size,working_folder_MB=round(mb,2))
 print(json.dumps(stats,ensure_ascii=False,indent=2))
 Path('private/audit.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
if __name__=='__main__':audit()
