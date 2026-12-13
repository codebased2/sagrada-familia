from search import *
from io import BytesIO
import csv,hashlib
from PIL import Image
study=Path('evidence/ICGC-early-study')
study.mkdir(exist_ok=True)
(study/'CREDITS.txt').write_text('Institut Cartogràfic i Geològic de Catalunya (ICGC)\n1912 and 1955. Família Cuyàs • 1929. Josep Gaspar i Serra • 2009 index. Cartoteca de Catalunya.\nStudy and research only. All in copyright. Retain sources.csv and author, institution and reference number. No film, publication or other reuse without permission from the copyright holder.\n')
cols='filename,date,title,collection_id,author,digital_publisher,rights,permission,record,source,dimensions,sha256'.split(',')
table=study/"sources.csv"
rows=[]
todo=[('gaspar',0),('gaspar',1),('gaspar',2),('cuyas',2272),('cuyas',1147),('fotoplanols',2172)]
if len(sys.argv)>1:todo.extend([('fotoplanols',int(n)) for n in sys.argv[1:]])
for c,id in todo:
 try:
  rec=item(c,id)
  source=rec['imageUri']
  md={v['label']:v['value'] for v in rec['fields'] if v.get('value')}
  if c=='fotoplanols' and id!=2172:
   md={v['label']:v['value'] for v in item(c,1809)['fields'] if v.get('value')}
   md.update(Registre='CETFA-'+str(id))
  if id==2172:source=source.replace('/full/full/','/full/!1280,1280/')
  if 'estudi o recerca' not in md.get("Permís d'ús",''):continue
  if not source.startswith(urlbase+'/'):continue
  path=study/(md['Any original']+'_'+md['Registre']+'.jpg')
  data=get(source,path)
  if not data:continue
  dims=Image.open(BytesIO(data)).size
  Image.open(BytesIO(data)).verify()
  rows.append([path.name,md['Any original'],md['Títol'],md['Registre'],md['Autor'],md['Editor digital'],md['Drets'],md["Permís d'ús"],f'{urlbase}/digital/collection/{c}/id/{id}/',source,'x'.join(map(str,dims)),hashlib.sha256(data).hexdigest()])
  print('Collected',id,path,dims,flush=True)
  with table.open("w") as f:
   writer=csv.writer(f)
   writer.writerow(cols)
   writer.writerows(sorted(rows))
 except Exception as e:print(e,flush=True)
