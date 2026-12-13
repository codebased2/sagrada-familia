from maps import *
from sheets import sheet
from io import BytesIO
def run():
 out=[]
 for k in range(2437,2449):
  path='private/city1903-'+str(k)+'.jpg'
  d=cached(f'{base}/iiif/2/catalunya:{k}/full/!760,760/0/default.jpg',path)
  if not d:continue
  try:
   with Image.open(BytesIO(d)) as i:i.verify()
   out.append(dict(id='CAT'+str(k),year='1903',title='Municipal survey  /  Sheet '+str(k-2436),author='Ajuntament de Barcelona · ICGC',local_file=path))
  except Exception as e:print(e,flush=True)
 sheet(out,'Barcelona   /   Municipal survey','1903','Institut Cartogràfic i Geològic de Catalunya    ·    Cat. 2457    /    CC BY 4.0','private/proofs')
if __name__=='__main__':run()
