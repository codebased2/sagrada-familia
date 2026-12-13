"""Collect dated research-permitted images. Keep manifests and author rights."""
from search import *
from io import BytesIO
from PIL import Image
import csv, hashlib
study=Path("evidence/ICGC-study")
study.mkdir(exist_ok=True)
table=study/"sources.csv"
cols='filename,date,title,collection_id,author,digital_publisher,rights,permission,record,source,dimensions,sha256'.split(',')
entries=[8585,8251,20591,20688,10645,5949,2079,9963,14987,12120,15668,15049,10332,20099,10664,11717,11968,9367,19569,11411,23344,19842,6861,6607,4026,23143,16948,17772,17776,1739,19881]
rows=[]
for id in entries:
 try:
  info=item("fsace",id)
  md={v['label']:v['value']for v in info['fields'] if v.get('value')}
  if not any(patt in md.get("Permís d'ús",'') for patt in ('estudi o recerca','creativecommons.org/licenses/by/')):continue
  uri=info['imageUri']
  if not uri.startswith(urlbase+'/'): continue
  path=study/(md['Data original']+'_'+md['Registre']+'.jpg')
  data=get(uri,path)
  if not data:continue 
  dims=Image.open(BytesIO(data)).size
  Image.open(BytesIO(data)).verify()
  rows.append([path.name,md['Data original'],md['Títol'],md['Registre'],md['Autor'],md['Editor digital'],md['Drets'],md["Permís d'ús"],f'{urlbase}/digital/collection/fsace/id/{id}/',uri,'x'.join(map(str,dims)),hashlib.sha256(data).hexdigest()])
  print('Collected',id,path,dims,flush=True)
  with table.open("w") as f:
   writer=csv.writer(f)
   writer.writerow(cols)
   writer.writerows(sorted(rows))
 except Exception as e:print(e,flush=True)
