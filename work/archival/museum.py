from mdc_collect import *
from pathlib import Path
from subprocess import run
import json
base='https://www.museunacional.cat/sites/default/files/'
def collect():
 for fn in ['peus_foto_gaudi','dossier_premsa_gaudi_cast_0','leafletgaudi']:
  pdf='tmp/pdfs/'+fn+'.pdf'
  res=cached(base+fn+'.pdf',pdf)
  if not res:continue
  print(fn,len(res),flush=True)
  run(['pdftotext','-layout',pdf,pdf.replace('.pdf','.txt')],check=True)
  for i,p in enumerate(Path(pdf.replace('.pdf','.txt')).read_text().split('\f')):
   t=[r.strip() for r in p.splitlines() if re.search('Sagrada|Incendi|Workshop',r,re.I)]
   if t:print(i+1,t[:2],flush=True)
if __name__=='__main__':collect()
