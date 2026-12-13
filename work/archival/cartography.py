from maps import *
from io import BytesIO
def collect():
 rows=[]
 for i in [2290,1207,2347,2457,1659,3457,2917,2365,1335,2309,4059,3189]:
  try:
   m=row(i)
   if not m:continue
   fields={k['label']:k['value'] for k in m['fields'] if k.get('value')}
   rights=fields.get('Drets','')
   if 'creativecommons.org/licenses/by/4.0' not in rights and 'creativecommons.org/publicdomain/mark/' not in rights:continue
   im=m['imageUri']
   if not im.startswith('https://cartotecadigital.icgc.cat'):continue
   info=cached(im.replace('/full/full/0/default.jpg','/info.json'),'private/map-'+str(i)+'-info.json')
   doc=json.loads(info)
   if max(doc['width'],doc['height'])>5600:
    im=im.replace('full/full/0','full/!5600,5600/0')
   path='files/CAT'+str(i)+'.jpg'; data=cached(im,path,2.5)
   if data:
    with Image.open(BytesIO(data)) as j:
     print('saved',i,j.size,len(data),flush=True);j.verify()
    tag='CAT'+str(i)
    rows.append(dict(id=tag,year=fields['Any original'],title=fields['Títol'],author=' · '.join(filter(None,[fields.get('Autoria'),fields.get('Altres autories'),'Institut Cartogràfic i Geològic de Catalunya',fields.get('Registre')])),source_url=f'https://cartotecadigital.icgc.cat/digital/collection/catalunya/id/{i}/',license=('Public Domain Mark 1.0' if '/publicdomain/' in rights else 'CC BY 4.0'),local_file=path,notes='Map. '+fields.get('Escala','')+'. Planned grids and proposals may coexist with built streets.'))
    Path('private/maps_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
  except Exception as e:
   print('failed',i,e,flush=True)
if __name__=='__main__':collect()
