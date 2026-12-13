from acquire import combine
from observations import NOTES
from pathlib import Path
import json,csv,re,html,hashlib,datetime,collections
from film_source import sources
from guides import guides
from additions import more_films,museum
from engineering import engineering,DESIGN_IDS
fields=['id','year','title','author','source_url','license','local_file','notes']
def read(z):
 p=Path('private/'+z+'.json')
 return json.load(open(p)) if p.exists() else []
def yearstr(t):
 t=t.replace('ca. ','c. ').replace('circa ','c. ').strip('[]')
 if t in ('188u','188-'):return '1880s'
 if t=='192-':return '1920s'
 if t=='193-':return '1930s'
 if t.lower() in ('unknown date','unknown','?',''):return 'Undated'
 t=re.sub(r'^(Entre|Between|between) (\d{4}) (i|and) (\d{4})',r'\2–\4',t)
 t=re.sub(r'^(\d{4})-(\d{4})$',r'\1–\2',t)
 return t
def yr(t):
 m=re.search(r'(?:18|19|20)\d\d',t)
 return int(m.group(0)) if m else 9999
def cleanup(r):
 for k in fields:
  r[k]=' '.join(str(r[k]).replace('\u200b','').split()).replace('; ·',' ·')
  if r[k][:1] in ['=', '+', '@']:r[k]="'"+r[k]
 r['year']=yearstr(r['year'])
 assert r['id'] and r['title'] and r['author'] and r['license'] and r['source_url'].startswith('https://'),r
 if r['local_file']:assert Path(r['local_file']).is_file(),r
 return r
def mdc():
 rows=[]
 skip={'MAFCECCF45542','MAFCECCF10458','MAFCECCF13734','MAFCECCF51819','MBCSALVANY7928'}
 for r in read('research_catalog')+read('extra_catalog'):
  if r['id'] in skip:continue
  coll,rn=r['source_url'].split('/collection/')[1].split('/id/')
  obj=read('mdc/'+coll+'_'+rn)
  d={f['label']:f['value'] for f in obj['fields'] if f.get('value')}
  r['year']=d.get('Data del document original',d.get('Data document original',r['year']))
  right=d.get('Gestió dels drets (Europeana)',d.get('Gestió dels drets',''))
  if '/publicdomain/mark/' in right:
   r['license']='Public Domain Mark 1.0'
   r['author']=d['Autor']+' · '+d['Editor']+' · '+d['Font'].split('. ',1)[-1]
  elif 'by-nc-nd' in right:
   r['license']='Study only. CC BY-NC-ND '+right.rstrip('/').split('/')[-1]+'. ' + right
  elif 'by-' in right or 'rightsstatements' in right:
   r['license']='Study only. '+right
  else:r['license']='Study only. Check the source record for terms.'
  if r['id'] in ('MAFCECIN18822','MAFCECIN18815','MAFCECIN18790'):
   r['title']='Barcelona Cathedral · City context · Original caption “'+r['title']+'”'
  if r['id'] in NOTES:r['notes']=NOTES[r['id']]
  elif r['id']=='MGAUDI269':r['notes']='The catalogue lists 1885, earlier than the named draughtsman’s birth. Treat this as a record of an earlier design with an uncertain drawing date.'
  elif r['id'] in ('MGAUDI276','MGAUDI259'):r['notes']='A drawing by Josep Maria Jujol in the Càtedra Gaudí collection.'
  elif r['id'].startswith('MAFCECIN18'):r['notes']='First floodlighting of the Nativity ensemble, during the 1952 Eucharistic Congress.'
  elif r['id'].startswith('MGAUDI'):r['notes']='Archival design study by Joan Matamala i Flotats. The catalogue date may cover several decades.'
  elif r['id'].startswith('MFOTOSOC'):r['notes']='An outdoor choral gathering in front of the unfinished church on 11 December 1921.'
  elif r['id']=='MBCSALVANY5884':r['notes']='A model of the portal in the workshop surrounded by high timber staging.'
  elif r['id']=='MBCSALVANY5445':r['notes']='Hazy rooftop views from the bell tower in 1919.'
  elif r['id']=='MBCSALVANY5766':r['notes']='The entrance to a cloister section seen from the yard.'
  elif r['id']=='MBCSALVANY5317':r['notes']='A richly moulded doorway and the base of an adjacent wall.'
  elif r['id']=='MAFCECIN43':r['notes']='The inner Nativity wall, viewed steeply upward toward a large circular window.'
  elif r['id']=='MAFCECO5240':r['notes']='A steep downward view showing the topography of the pinnacles and worksite in the 1940s.'
  elif r['id']=='MAFCECPZ5047':r['notes']='The high narrow frame for lifting stone is visible between the central pair of belfries.'
  elif r['id']=='MAFCECPZ2052':r['notes']='A working household roof with a small poultry enclosure. The towers rise in the distance.'
  elif r['id']=='MAFCECPZ3116':r['notes']='A close side view of apsidal pinnacles and terminal sculptures.'
  elif r['id']=='MAFCECPZ3230':r['notes']='Rosary chapel ornament in a stereo photographic pair.'
  else:r['notes']=r['notes'] or 'See the archive for the original description and date.'
  rows.append(r)
 return rows
def ortho():
 rows=[]
 for r in read('ortho_catalog'):
  p=read(r['id'])['features'][0]['properties']
  date1=p['data_inicial'].split(' ')[0].replace('/','-')
  date2=p['data_final'].split(' ')[0].replace('/','-')
  date_full=date1+(' to '+date2 if date1!=date2 else '')
  r['year']=date1.split('-')[0]
  r['notes']='Survey date at the centre, '+date_full+'. Source sampling '+str(p['gsd'])+' m. North up. Each image covers 768 m × 768 m, centred on ETRS89 / UTM zone 31N (430987 E, 4583894 N). Above-ground structures can lean in the photographs.'
  rows.append(r)
 return rows
def commons(sel=True):
 allrows=combine()
 pick=[m['id'] for m in read('queue')]
 adds=['W95898976','W23859568','W6788714','W6788707','W7009463','W149028639','W100213206','W100222548','W100240491','W100292301','W63967870','W63966630','W63967864','W63967862','W63967863','W50743781','W6404902','W54314920','W50215561','W50213912','W64023544','W63965392','W63989789','W63989792','W63989793']
 pick.extend(adds)
 rows=[]
 receipts=read('receipts') or {}
 for id,r in allrows.items():
  if (id in pick)!=sel:continue
  if id=='W167464289' or 'mdc.csuc.cat' in r.get('Credit',''):continue
  fname=r['filename'];fn='files/'+id+Path(fname).suffix.lower();published=r.get('DateTimeOriginal','').strip()
  if id in receipts:fn=receipts[id]['path']
  if not Path(fn).exists():fn=''
  title=Path(fname).stem.replace('_',' ')
  year=published
  note=NOTES.get(id,'')
  if re.match(r'^\d\d\d\d-',published):year=published[:4]
  elif re.match(r'^(before |circa )?\d{4}s?$',published):year=published
  else:
   rawyear=re.search(r'(?:18|19|20)\d{2}s?$',r.get('catalog',''))
   match=re.search(r'(?:18|19|20)\d{2}',published)
   year=rawyear[0] if rawyear else (match[0] if match else 'Undated')
  correct={'W109758727':'1883','W109758732':'1890','W25162355':'1905','W23859568':'c. 1915','W37541976':'1920–1930','W6404902':'1990s','W54314920':'1980s','W523499':'2002','W3090937':'2002','W99747483':'1988','W198715393':'1905','W27381502':'2013','W129743359':'1998'}
  if id in correct:year=correct[id]
  if 'IBÉRICA' in title:year='1917';note=note or 'Pages from the technical magazine Ibérica. Publication date appears in the item title.'
  if id in ('W54314920','W6404902','W547989','W547990','W3090937'):
   note=(note+' ' if note else '')+'Approximate date from the Commons category. The record lacks a precise capture date.'
  author=r.get('Artist','').strip()
  if author in ('','Anonymous Unknown author','Unknown author Unknown author','Unknown author','?','Q137858620'):author='Unknown photographer'
  if 'ETH-BIB' in fname:author+=' · ETH-Bibliothek Zürich, Bildarchiv'
  if author=='Harry Pot / Anefo':author+=' · Nationaal Archief, The Hague'
  if id=='W95898976':
   title='La catedral dels pobres · study on paper'
   author='Joaquim Mir i Trinxet · Museu Nacional d’Art de Catalunya'
   year='c. 1898'
   note='Study on paper in Conté pencil, charcoal, chalk and gouache, Museu Nacional d’Art de Catalunya 220124-000. The painting with the same title is a separate work.'
  if id in ('W1426098','W1426126'):author='Charles Curling'
  if id=='W523499':author='Ragesoss'
  if id=='W146394788':author+=' · Spaarnestad Photo';year='1925–1926'
  if id=='W25162355':author+=' · Museu d’Art Jaume Morera'
  if id.startswith('W129708') or id=='W131967687':author+=' · La Ilustració Catalana'
  if id.startswith('W109758'):author+=' · La Ilustració Catalana'
  if 'IBÉRICA' in title:author='Ibérica · contributor unidentified'
  if id=='W147888034':author='Antoni Gaudí · published by Isidre Puig i Boada'
  if id=='W23859257':author='Smile Comunicación Estratégica · uploader'
  if id=='W23859017':author+=' · uploaded by Smile Comunicación Estratégica'
  if id=='W123594978':author='Francisco de Paula del Villar y Lozano'
  if id.startswith('W1002') and 'KITLV' in fname:
   author+=' · Leiden University Libraries, KITLV collection'
   if 'Published: 1935.' in r.get('ImageDescription',''):
    year='1935';note=(note+' ' if note else '')+'Leiden gives 1935 for publication. The photograph may be earlier.'
  if not note and 'school building' in r.get('catalog','').lower():note='Reference for the school building or its daily life.'
  if not note and 'Plan' in r.get('catalog',''):note='Drawing or photographic reproduction. Dates can refer to a later publication or photograph.'
  if not note and r.get('catalog','').startswith('Construction'):note='Construction photograph. Compare with the other views from the same period.'
  if not note:note='Historical photograph. Original caption and provenance appear in the source record.'
  if not fn:note+=' Source link only.'
  if not sel:note='Additional catalogue lead. Image and capture date have not been independently checked.'
  dutch={d['id']:d for d in read('dutch_catalog')}
  if id in dutch:
   dutch[id]['notes']=NOTES.get(id,dutch[id]['notes'])
   rows.append(dutch[id]);continue
  rows.append(dict(id=id,year=year,title=title,author=author,source_url=r['page'],license=r.get('LicenseShortName','Consult source')+' · Wikimedia Commons',local_file=fn,notes=note))
 return rows
def upc():
 out=[]
 for r in read('upc_ord'):
  r['year']=r['year'].strip('[]')
  r['author']=r['author'].replace('No identificat','Unknown photographer')
  r['license']='Public Domain Mark 1.0 · Original scan access restricted under UPC heritage policy.'
  nv=r['id'][-3:]
  r['notes']='UPC collection record. '+{
  '094':'Unfinished supports deep in the crypt.','122':'Crypt construction.','114':'Pointed arch and a pier formed from multiple narrow shafts.','095':'A profile portrait from the early works.','116':'The first crypt walls and columns, reproduced by La Ilustració Catalana in 1906.','112':'Prickly pear and the first level of the apse.','108':'Central crypt piers and ambulatory, with workers and machinery.','120':'Early crypt works.','105':'Crypt ambulatory and pointed arcades.','109':'Carved foliage on the ambulatory capitals.','099':'A shell-shaped basin mounted on the crypt wall.','100':'A vegetable garden in front of the early apse and crypt windows.','102':'Horse and cart beside materials and workers at the beginning of apse construction.','115':'A timber crane beside the crypt works.','118':'Altar fittings and three-legged candle stands.','107':'Interior of the apse with its stone window frames complete.','097':'Early crypt reference.','121':'Vault supports and the completed Saint Joseph chapel.','103':'Closely clustered shafts around a central pier.','104':'Apse work above a roofed crypt.','110':'Workers and supplies on the newly roofed crypt.','106':'A completed crypt vault and helical side stair.','111':'An unfinished section of the crypt interior.','098':'Wrought iron candelabrum.','113':'Altar and central space in the crypt.','119':'Saint Joseph chapel in the central apse of the crypt.','117':'Unroofed central crypt during construction.','096':'Builders and material staging above the roofed crypt.','101':'Scaffold structure and workers among the stored building materials.'}.get(nv,'An archival image catalogued by the Càtedra Gaudí.')
  out.append(r)
 return out
def type_of(r):
 fid=r['id']
 if fid in ('W111386371','W149028640','W149091894'):return 'Designs'
 if fid in ('W95898976','MNAC212858'):return 'Artwork'
 if fid.startswith('GUIDE'):return 'Research guides'
 if fid.startswith('UPCGRIMA'):return 'Engineering studies'
 if fid in DESIGN_IDS:return 'Designs'
 if fid.startswith('ICGC'):return 'Aerial surveys'
 if fid.startswith('CAT'):return 'City maps'
 if fid.startswith(('V','REEL')):return 'Film'
 if fid.startswith(('MGAUDI','MCTURISTICS','MCARTELLSTUR')) or fid in ('MAFCECCF13356','W120563420','W123594978','W123594916','W23859017','W23859257','W27381186','W23183372','W147888034','W105453575','W6788714','W6788707','W7009463','W147863383','W63967870','W63966630') or re.search(r'[Mm]aqueta ',r['title']):return 'Designs'
 return 'Photographs'
def save(out,rows):
 with open(out,'w',encoding='utf-8',newline='') as file:
  wr=csv.DictWriter(file,fieldnames=fields);wr.writeheader()
  for r in rows:wr.writerow(r)
def chronolist():
 rows=read('chronology_catalog')
 for r in rows:
  p=Path('research')/(r['id']+'.jpg')
  if p.exists():r['local_file']=str(p)
  if r['id'] in NOTES:
   caveat=' The year comes from the linked chronological index. The underlying page may have been updated.'
   caution=caveat if caveat in r['notes'] else ''
   r['notes']=NOTES[r['id']]+caution
 return rows
def build():
 maps=read('maps_catalog')+read('atlas_catalog')+read('district_catalog')
 for r in maps:
  if r['id']=='CAT1659':r['notes']='1933–36 municipal survey, sheet C1. Coastal industries and the seafront provide background context.'
  if r['id']=='CAT1207':r['notes']='The ICGC catalogue suggests this may be a later manuscript copy of the 1885 map.'
  if r['id'] in ('CAT2442','CAT2444'):r['source_url']=r['source_url'].replace('/2457/rec/1','/'+r['id'][3:]+'/')
 films=read('video_catalog')+sources()+more_films()
 for r in films:
  if r['id'] in NOTES:r['notes']=NOTES[r['id']]
  if r['id']=='V18494-to-catch-a-dream-vwr':r['title']='To Catch a Dream · Spain and Iberia Airlines'
 rows=[cleanup(r) for r in (mdc()+ortho()+maps+films+upc()+commons()+engineering()+museum()+chronolist()+guides())]
 assert len(rows)==len({r['id'] for r in rows}), 'repeated identifiers'
 rows.sort(key=lambda r:(yr(r['year']),not bool(r['local_file']),r['id']))
 save('index.csv',rows)
 supplementary=[cleanup(r) for r in commons(False)]
 save('further-sources.csv',supplementary)
 print('Primary',len(rows),'Local',sum(bool(r['local_file']) for r in rows),'Additional links',len(supplementary))
 print(collections.Counter(type_of(r) for r in rows))
 return rows
if __name__=='__main__':build()
