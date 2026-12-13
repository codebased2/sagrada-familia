from request_files import *
def download(keys):
 rows=json.loads(Path('meta/all_commons.json').read_text())
 for key in keys:
  r=rows[key];name=str(r['id']) if key!='11336589' else 'Sf_gp';path=f'sources/{name}.jpg'
  if Path(path).exists():continue
  for i in range(2):
   try:
    b=getf(r['url'],path,maxb=r['size']+1024,timeout=190)
    if b:
     assert len(b)==r['size'] and hashlib.sha1(b).hexdigest()==r['sha1'],key
     print('verified',name,r['width'],r['height'],r['LicenseShortName'],flush=True)
    break
   except RuntimeError as e:
    sec=int(str(e).split()[-1]);print('Limit',sec,flush=True)
    if i>=1:return
    time.sleep(max(46,sec))
  time.sleep(11)
if __name__=='__main__':download(sys.argv[1:])
