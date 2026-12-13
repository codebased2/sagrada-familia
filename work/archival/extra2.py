from mdc_collect import *
import re
def main():
 hits=[]
 for i in [1,2]:
  hits+=json.load(open(f'private/mdc_all{i}.json'))['items']
 keep=[s for s in hits if s['collectionAlias'] in ('gaudi','afcecpz','afceco','FotosOC','cturistics','cartellstur') and s['filetype'] in ('jpg','jp2') and not re.search('ànec|Necropolis',s['title'],re.I)]
 order='273 272 275 245 226 223 221 208 126 188 238 263 235 5240 5047 2052 727'.split()
 keep.sort(key=lambda x:order.index(x['itemId']) if x['itemId'] in order else 50);rows=[]
 for s in keep:
  coll=s['collectionAlias'];k=s['itemId'];fid='M'+coll.upper()+k
  data=cached(base+f'/digital/api/singleitem/collection/{coll}/id/{k}',f'private/mdc/{coll}_{k}.json')
  if not data:continue
  m=json.loads(data)
  d={f['label']:f['value'] for f in m['fields'] if f.get('value')}
  owner=d.get('Institució dipositària',d.get('Editor','Memòria Digital de Catalunya'))
  if 'Excursionista' in owner:owner='Arxiu Fotogràfic Centre Excursionista de Catalunya'
  if coll=='gaudi':owner='Càtedra Gaudí · Escola Tècnica Superior d’Arquitectura de Barcelona · Universitat Politècnica de Catalunya'
  au=d.get('Autor','Unknown photographer');sig=d.get('Identificador',d.get('Signatura',''))
  cc=d.get('Gestió dels drets (Europeana)','')
  desc=d.get('Gestió de drets',d.get('Gestió dels drets',''))
  im=m.get('imageUri','') or '';fn=''
  if im.startswith(base+'/') and ('estudi o recerca' in desc or 'creativecommons.org/licenses/' in cc or 'creativecommons.org/publicdomain/' in cc):
   dest='research/'+fid+'.jpg'
   data=cached(im,dest)
   if data:
    try:
     with Image.open(BytesIO(data)) as img:img.verify()
     fn=dest
    except Exception as e:print('image error',e,im,flush=True)
  date=d.get('Data del document original',d.get('Data document original','Undated')).strip('[]')
  print(fid,date,d['Títol'][:65],fn,flush=True)
  rows.append(dict(id=fid,year=date,title=d['Títol'],author=' · '.join(filter(None,(au,owner,sig))),source_url=base+f'/digital/collection/{coll}/id/{k}',license=('Study only. '+cc+' '+desc).strip(),local_file=fn,notes=d.get('Descripció física','').split(';')[0]))
  Path('private/extra_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
if __name__=='__main__':main()
