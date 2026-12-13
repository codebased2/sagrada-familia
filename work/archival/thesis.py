from mdc_collect import cached,Path,json,hashlib
from pypdf import PdfReader
from subprocess import run
base='https://upcommons.upc.edu/server/api/core/bitstreams/'
docids=['c31a7701-615a-4a66-a67f-8ea86587a825','3e32452e-615d-444b-9d92-22c7fd6c220b','82b5c40e-9013-4cd3-b094-70a987f9c90f','c58c244c-bef0-4c4d-b632-b1b202da26ab']
def collect():
 Path('tmp/pdfs').mkdir(exist_ok=True,parents=True)
 for chap,id in enumerate(docids,2):
  meta=cached(base+id,'private/thesis'+str(chap)+'.json',1.8)
  if not meta:continue
  rec=json.loads(meta)
  total=rec['sizeBytes']
  print(chap,total,rec['name'],flush=True)
  if total>28000000:continue
  dest='tmp/pdfs/chapter'+str(chap)+'.pdf'
  data=cached(base+id+'/content',dest,1.8)
  if not data:continue
  assert hashlib.md5(data).hexdigest()==rec['checkSum']['value']
  print('OK',dest,len(PdfReader(dest).pages),flush=True)
  run(['pdftotext','-layout',dest,dest.replace('.pdf','.txt')],check=True)
def parent():
 bundle=cached(base+docids[2]+'/bundle','private/thesis_bundle.json')
 if bundle:
  uri=json.loads(bundle)['_links']['item']['href']
  item=cached(uri,'private/thesis_item.json')
  if item:
   m=json.loads(item)
   print(m['name'],m['handle'],m['uuid'])
   print({k:[v['value'] for v in arr] for k,arr in m['metadata'].items() if k.startswith(('dc.date.','dc.title','dc.rights','dc.contributor'))})
if __name__=='__main__':collect();parent()
