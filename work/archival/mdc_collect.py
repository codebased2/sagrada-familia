from mdc import *
from io import BytesIO
def cached(url,path,pause=1.65):
 p=Path(path)
 if p.exists():return p.read_bytes()
 try:
  time.sleep(pause)
  r=requests.get(url,headers=HEAD,timeout=33)
  if r.status_code==429:
   print('Rate limited, pausing',r.headers.get('Retry-After'),flush=True)
   time.sleep(max(120,int(r.headers.get('Retry-After',600))));return None
  if r.status_code==200:
   p.write_bytes(r.content);return r.content
  print(r.status_code,url,flush=True)
 except Exception as e:print(e,flush=True)
 return None
def harvest(coll='afcecag'):
 if coll=='afcecag':
  hits=json.load(open('private/mdc_search'))
 else:
  url=f'{base}/digital/api/search/collection/{coll}/searchterm/Sagrada%20Fam%C3%ADlia/field/title/mode/exact/conn/and/maxRecords/100'
  data=cached(url,f'private/mdc/search_{coll}.json')
  if not data:return []
  hits=json.loads(data)
 print('found',coll,hits['totalResults'],flush=True)
 return [(c['collectionAlias'],str(c['itemId'])) for c in hits['items'] if c.get('filetype') in ('jpg','jp2','jpeg','tif') and not re.search(r'Aiguafreda|Doria|Holy Family|retaule|Sant Josep Oriol|Verg[e]|^Quadre|Pintura|de la Seu|oli sobre|Solsona|Rafael|Sebastià|Rupit|Roma|La Garriga',c['title'])]
def record(c,k):
 path=f'private/mdc/{c}_{k}.json';url=base+f'/digital/api/singleitem/collection/{c}/id/{k}'
 data=cached(url,path)
 if not data:return
 try:m=json.loads(data)
 except Exception:return
 fields={v['label']:v['value'] for v in m.get('fields',[]) if v.get('value')}
 title=fields.get('Títol',''); dat=fields.get('Data document original',''); au=fields.get('Autor','Desconegut')
 rights=fields.get('Gestió dels drets',''); ccrights=fields.get('Gestió dels drets (Europeana)','')
 owner=fields.get('Institució dipositària','')
 if 'Centre Excursionista' in owner:owner='Arxiu Fotogràfic Centre Excursionista de Catalunya'
 im=m.get('imageUri','') or ''
 fid=fields.get('Identificador',c+'_'+k)
 rid='M'+c.upper()+k; filename=''
 if im.startswith(base+'/') and ('estudi o recerca' in rights or 'creativecommons.org/publicdomain/' in ccrights or 'domain' in rights.lower() or 'creativecommons.org/licenses/by' in ccrights):
  dest='research/'+rid+'.jpg'
  data=cached(im,dest)
  if data:
   try:
    with Image.open(BytesIO(data)) as i:i.verify()
    filename=dest
   except Exception as e:print('image error',e,im,flush=True)
 print(rid,dat,title[:60],fid,filename,flush=True)
 return dict(id=rid,year=dat.strip('[]'),title=title,author=au+' / '+owner+' · '+fid,source_url=base+f'/digital/collection/{c}/id/{k}',license=('Research only. '+ccrights+' '+rights).strip(),local_file=filename,notes='Study reference only. Source catalog dates may be approximate.')
def main():
 pool=[('afceccf','35055'),('afcecag','46808'),('afcecag','46694'),('afcecag','2457'),('afcecag','2562'),('afcecag','20537'),('afcecag','22452'),('afcecag','5659'),('afcecag','51703'),('afcecag','20076'),('afceccf','35045'),('afceccf','93'),('afceccf','6363'),('afceccf','6421'),('bcsalvany','1001'),('bcsalvany','1005'),('bcsalvany','9643'),('ffmgausachs','320')]
 rows=[];seen=set()
 for coll in ('afcecag','afceccf','afcecoz','afcecin','bcsalvany','ffmgausachs'):
  pool.extend(harvest(coll))
  for c,k in pool:
   if (c,k) in seen:continue
   seen.add((c,k))
   row=record(c,k)
   if row:
    rows.append(row); Path('private/research_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
   if len(rows)>=135:return
if __name__=='__main__':main()
