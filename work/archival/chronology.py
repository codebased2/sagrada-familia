from chronology_items import scan,path,items,Path,BeautifulSoup,fid
import json,re,time,requests,io
from collections import Counter
from PIL import Image
BASE='https://www.sagradafamiliagaudi.com/'
ARCHIVE='Fotocronología · Alexander Menzinsky'
PERM='Study only. Rights vary by photographer. Consult the source record before reuse.'
def caption(r):
 p=path(r['source_url'])
 soup=BeautifulSoup(p.read_bytes(),'html.parser')
 lines=[(' '.join(n.get_text(' ',strip=True).split())) for n in soup.select('p,tr,td')]
 valid=[t for t in lines if len(t)<250 and any(w in t.lower() for w in ('cesión del','cession of','flickr.com','cortesía de','courtesy of','panoramio.com','©','autor ','anónimo','menzinsky','foto de'))]
 line=''; name=''
 for check in ['cesión del','cession of','cortesía de','courtesy of','flickr.com','panoramio.com','©','autor ','anónimo','menzinsky','foto de']:
  matches=[t for t in valid if check in t.lower() and (' ' in t) and not t.lower().startswith('http')]
  if matches:
   line=min(matches,key=len);break
 if not line:line=r['credit']
 if re.search('cesión del|cession of',line,re.I):return 'Junta Constructora del Temple Expiatori de la Sagrada Família'
 if re.search('anónimo|anonymous',line,re.I):return 'Unknown photographer'
 credit=r['credit']
 if re.search('cesión del|cession of',credit,re.I):return 'Junta Constructora del Temple Expiatori de la Sagrada Família'
 if re.search('anónimo|anonymous|from a group of slides|cruise on a yacht|grupo de diapositivas',credit,re.I):return 'Unknown photographer'
 for party in ('Fotos Salvador','Alexander Menzinsky','Rainer Menzinsky','Archivo Cuyás'):
  if party in credit:return party
 if '/' in line.split('http')[0] or not line:
  line=re.split(r'http|www\.',credit,flags=re.I)[0].strip(' -')
  line=re.split(r'\b(?:18|19|20)\d\d\s*-\s*',line)[-1]
  line=re.split(r'courtesy of|©',line,flags=re.I)[-1]
 line=re.split(r'http|www\.',line,flags=re.I)[0]
 line=re.sub(r'^((?:cortesía de|courtesy of|©|autor|foto de|fotografía de)\s*[/:]?\s*)+','',line,flags=re.I)
 line=re.sub(r'\b(?:18|19|20)\d\d\b.*','',line)
 return line.strip(' -·/.:,()©')
def refine(r):
 t=r['title'].strip(' .')
 if len(t)>125:t=t[:125]
 author=caption(r)
 return author,t
def info():
 rec=scan(); invalid=[]
 print(len(rec))
 tab=Counter(refine(r)[0] for r in rec)
 for a,n in tab.most_common():print(n,str(a)[:150])
def get_images():
 sess=requests.Session()
 sess.headers.update({'User-Agent':'SagradaChronology/1.0 (individual Barcelona architectural study; source research only)'})
 candidates=sorted(scan(),key=lambda r:(not(1930<=int(r['year'])<=1985),r['year'],r['path']))
 for i,r in enumerate(candidates):
  dest=Path('research')/(r['id']+'.jpg')
  if dest.is_file():continue
  allowed=[u for u in r['thumbs'] if u.startswith(BASE) and 'index.jpg' in u.lower()]
  if len(allowed)>1:
   hits=[u for u in allowed if r['year'] in u]
   if len(hits)==1:allowed=hits
  if len(allowed)!=1:
   print('Missing unique study preview',r['id'],len(allowed),flush=True);continue
  if i%10==0:
   used=sum(p.stat().st_size for p in Path('.').rglob('*') if p.is_file())
   if used>567*1024**2:print('Stopping at folder cap',used,flush=True);return
  time.sleep(4.2)
  try:
   resp=sess.get(allowed[0],timeout=30)
   if resp.status_code in (403,429):print('Service wait',resp.status_code,resp.headers.get('Retry-After'));return
   resp.raise_for_status()
   if len(resp.content)>1_250_000:print('Oversized reference skipped',r['id'],len(resp.content));continue
   img=Image.open(io.BytesIO(resp.content))
   assert min(img.size)>100
   img.verify()
   dest.write_bytes(resp.content)
   if i%15==0:print(i,r['id'],r['year'],img.size,len(resp.content),flush=True)
  except Exception as e:print(type(e).__name__,str(e)[:95],r['id'],flush=True)
if __name__=='__main__':
 import sys
 if '--info' in sys.argv:info()
 if '--get' in sys.argv:get_images()
TOPICS={
'Cer[d]?enya-Mallorca':'View from the corner of Carrer de Sardenya and Carrer de Mallorca, on the Passion side.',
'Marina-Provenza':'View from Carrer de la Marina and Carrer de Provença, facing the Nativity side.',
'Provenza-Cerdenya':'View from Carrer de Provença and Carrer de Sardenya, beside the apse.',
'Abside y Portico':'The apse and adjacent portal.',
'Abside Reverso':'The inside face of the apse.',
'Abside Poniente':'The west flank of the apse.',
'Claustro y Abside':'The apse and adjoining cloister section.',
'Cipres Vista Nocturna':'The cypress on the Nativity façade at night.',
'Arbol de la Vida':'The Tree of Life over the central Nativity portal.',
'Taller y Nave Lateral':'Workshop and adjoining aisle.',
'Portal de la Caridad':'The central Charity portal of the Nativity façade.',
'Portal de la Esperanza':'The Hope portal of the Nativity façade.',
'Portal de la Fe':'The Faith portal of the Nativity façade.',
'Portico Natividad Reverso':'Inner face of the Nativity porch.',
'Campanarios Natividad Reverso':'The Nativity bell towers viewed from behind.',
'Portico Pasion Reverso':'View toward the inside face of the Passion façade.',
'Campanarios Pasion Reverso':'View toward the site of the Passion bell towers from within the basilica.',
'Pasion/Portico y Campanarios/Campanarios':'The bell towers on the Passion façade.',
'Pasion/Portico y Campanarios/Portico':'The projecting porch on the Passion façade.',
'Pasion/Portico y Campanarios':'The porch and towers of the Passion façade.',
'Natividad/Portico/Mirador':'The sculpted lookout on the Nativity porch.',
'Natividad/Campanarios':'The four towers of the Nativity façade.',
'Natividad/Portico':'The porch of the Nativity façade.',
'Fachada de la Natividad':'The Nativity side of the building.',
'Fachada de la Pasion':'The Passion side of the building.',
'Fachada de la Gloria':'The Glory side of the building.',
'Abside':'The apse on the Carrer de Provença side.',
'Cobertura Nave':'The central nave and its roof.',
'Crucero':'The crossing and adjacent structure.',
'Nave':'The nave and adjacent work.'}
def make_records():
 ls=[]
 for r in scan():
  a,t=refine(r)
  if len(a)>72 or '/' in a or not a:print('Needs credit verification',r['id'],a[:50]);a='Photographer listed at source'
  if a=='Junta Constructora del Temple Expiatori de la Sagrada Família':a='Arxiu del Temple Expiatori de la Sagrada Família'
  note=next((n for exp,n in TOPICS.items() if re.search(exp,r['path'])),'A view from the independent photographic chronology.')
  if 'Nocturna' in r['path'] and 'night' not in note:note+=' Night photograph.'
  if r['year'] not in r['path'] and r['year']!='1952':note+=' The year comes from the linked chronological index. The underlying page may have been updated.'
  if r['id']=='SF1547C0253':note='View from the Passion side before the 1954 foundations. The title names the side of the site and does not imply a completed façade in 1942.'
  if r['id']=='SFD5181CEDB':note='A photograph from the 35th International Eucharistic Congress, when the Nativity façade received its staircase and its first floodlighting.'
  if r['id']=='SFEABAB501D':note='The early Passion façade in 1963. The source discusses the increase in construction speed after the installation of a tower crane.'
  if 'Menzinsky' not in a:a+=' · '+ARCHIVE
  else:a+=' · Fotocronología'
  fp=Path('research')/(r['id']+'.jpg')
  ls.append(dict(id=r['id'],year=r['year'],title=t,author=a,source_url=r['source_url'],license=PERM,local_file=str(fp) if fp.exists() else '',notes=note))
 return ls
def save_catalog():
 ls=make_records()
 print(len(ls),'chronology items,',sum(bool(r['local_file']) for r in ls),'local')
 Path('private/chronology_catalog.json').write_text(json.dumps(ls,ensure_ascii=False,indent=1))
