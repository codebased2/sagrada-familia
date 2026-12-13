from maps import *
from sheets import sheet
from io import BytesIO
def run():
 out=[]
 for rec in json.load(open('private/icgc1686.json'))['objectInfo']['page']:
  k=rec['pageptr'];title=rec['pagetitle']
  path='private/city1933-'+k+'.jpg'
  d=cached(f'{base}/iiif/2/catalunya:{k}/full/!960,960/0/default.jpg',path)
  if not d:continue
  try:
   with Image.open(BytesIO(d)) as i:i.verify()
   out.append(dict(id='CAT'+str(k),year='1933–36',title=title,author='Ajuntament de Barcelona · ICGC',local_file=path));print('saved',k,title,flush=True)
  except Exception as e:print(e,flush=True)
 sheet(out,'Barcelona   /   Municipal survey','1933','Institut Cartogràfic i Geològic de Catalunya    ·    Cat. 1686    /    CC BY 4.0','private/proofs',False)
if __name__=='__main__':run()
