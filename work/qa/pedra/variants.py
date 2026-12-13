from request_files import *
data=json.loads(Path('meta/all_commons.json').read_text())
if __name__=='__main__':
 for n in sys.argv[1:]:
  r=data[n]; k=r['id']
  if Path(f'sources/{k}.jpg').exists():continue
  w=max(p for p in (960,1920,3840) if p<r['width'])
  u=geturl(r['title'],w).replace('upload.wikimedia','thumb.wikimedia')
  b=getf(u,f'sources/{k}.jpg',timeout=55)
  if b:print('Commons preview size',str(k),Image.open(BytesIO(b)).size,flush=True)
  time.sleep(4)
