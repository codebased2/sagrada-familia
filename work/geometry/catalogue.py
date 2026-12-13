"""Rebuild the architectural reference index and verify local files."""
from pathlib import Path
from datetime import datetime
from bs4 import BeautifulSoup
from PIL import Image
from urllib.parse import urlparse
from collections import Counter
import csv,re,json,hashlib
def read(f):return Path(f).read_text()
def load(f):return json.loads(read(f))
def csvout(f,rows):
 with open(f,'w',encoding='utf-8',newline='')as out:
  w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
index=[]; media=[]; hashes={}
def add(i,y,t,a,u,l,f,n):
 assert urlparse(u).scheme in ('http','https') and urlparse(u).netloc
 assert f and Path(f).is_file() and Path(f).resolve().is_relative_to(Path.cwd()),f
 assert i not in [r['id'] for r in index],i
 f=str(f)
 if f not in hashes:
  content=Path(f).read_bytes()
  hashes[f]=(len(content),hashlib.sha256(content).hexdigest())
  if f.endswith(('.png','.jpg')):Image.open(f).verify()
  if f.endswith('.pdf'):assert content[:4]==b'%PDF'
  if f.endswith('.glb'):assert content[:4]==b'glTF'
 index.append(dict(id=i,year=y,title=t,author=a,source_url=u,license=l,local_file=f,notes=n))
foundation='Fundació Junta Constructora del Temple Expiatori de la Sagrada Família'
rights='Copyright. Reference study only. No publication licence assumed.'
books=load('data/booklets.json')
titles=['Meaning of the Sagrada Família','Brief history of Temple construction','Gaudí and his followers. The workshop','Architecture of the Sagrada Família','Crypt, apse façade and Chapel of the Assumption','Nativity façade, cloister and portal of the Rosary','Passion façade, cloister and sacristy','Glory façade, Baptistery and Chapel of Penitence and the Sacrament','Interior of the Basilica','Bell towers, lanterns and sacristies']
details=['Symbolic order and material language.','Master plan, long elevation and changing silhouettes on pp. 3 and 6. The final state has no assigned year.','Plaster studies and workshop methods.','Ruled surfaces, catenary arches, columns and vault geometry.','Crypt floor plan, apse exterior and proposed chapel.','1925 photograph and Nativity elevation.','Elevation and profiles of the two porches.','Glory projection with two ranks of lanterns.','Interior plan, cross section, vaults, choir and furniture.','Tower positions, profiles, finials and sacristies.']
def bookauthor(i):
 return ('Armand Puig' if i==1 else 'Daniel Giralt-Miracle')+' (text), Pep Daudé (photographs)'+(', Rocío Márquez (illustrations)' if i!=3 else '')+' / '+foundation
for i,u in enumerate(books,1):
 k='F%02d'%i
 edition=re.search(r'Edition\s+(\d+/\d+)',read(f'data/{k}.txt')).group(1)
 add(k,2026,titles[i-1],bookauthor(i),u,rights,f'sources/{k}.pdf',f'English edition {edition}. '+details[i-1])
for i,y in ((2,2024),(4,2026)):
 k='B%02d'%i
 add(k,y,titles[i-1]+' · prior edition',bookauthor(i),read('data/'+k+'.url').strip(),rights,f'sources/{k}.pdf','Earlier edition retained for comparison. Use the F series for current status.')
views=load('data/view_info.json')
viewnames={'towers':'Positions and finished heights of the towers','crypt':'Crypt plan','apse':'Sanctuary and apse','passion':'Passion façade elevation','nativity':'Nativity façade elevation','glory':'Projected Glory façade','side':'Long elevation of the basilica','interior':'The interior at the crossing','vault':'Branching supports and vault geometry','site':'Plan of the church block','apse_ext':'Exterior of the chevet','pinnacle':'Tower finials and their markings','lanterns':'Geometry of the central towers','temple_overview':'Aerial view of the six completed central towers','sacristy':'Sacristy structure','Nativity1925':'Saint Barnabas bell tower under construction','nave_detail':'Nave, choir and vault details','main_choir':'Choir and interior details'}
viewnames.update({'stages':'Six phases of construction to the proposed completion','fruit_baskets':'Fruit, wheat and grapes above the side-aisle walls','apse_finials':'Apse pinnacles with botanical details','passion_1917':'The Passion porch drawing reproduced in the 2026 booklet','baptistery':'Proposed Baptistery elevation','columns':'Branching stones and lateral glazing','glazing':'West and east side glazing','apse_vault':'Gold apse hyperboloid and skylight'})
for k,(i,p,rect,w) in views.items():
 add('view-'+k,1925 if k=='Nativity1925' else 1917 if k=='passion_1917' else 2026,viewnames[k],bookauthor(i),books[i-1]+'#page='+str(p),rights,f'refs/{k}.png',f'Study detail from F{i:02d}, PDF p. {p}. Crop bounds in data/view_info.json.')
for label,url in load('data/reports_annual.json'):
 y=label.split()[-1];folder='refs/reports'
 add('report-'+y,y,'Sagrada Família · '+label,foundation,url,rights,'sources/Report'+y+'.pdf',f'Annual report. Extracted details in {folder}/R{y}-[PDF page]-[image].jpg.')
 for f in sorted(Path(folder).glob(f'R{y}-*.jpg')):
  page=f.stem.split('-')[1]
  media.append(dict(local_file=str(f),source_id='report-'+y,source_url=url+'#page='+page))
technical=load('data/structural.json')
for k,y,t,a,n in [('Jordi_Fauli',2018,'Com es fa realitat el projecte d’Antoni Gaudí per a la Sagrada Família','Jordi Faulí i Oller and Jordi Bonet i Armengol / Reial Acadèmia Catalana de Belles Arts de Sant Jordi','17 October. Dimensions of crossing and nave supports on pp. 8–10. Tower assembly on pp. 13–17. Photographs credited individually on p. 2.'),('Ingenia81',2019,'Completing the Sagrada Família · Ingenia 81, pp. 14–19','Hugh Ferguson with Tristram Carfrae / Royal Academy of Engineering','December. See PDF pp. 9–11 for manufacturing and placement of prestressed masonry. Image rights vary between Arup and the Foundation. Forecasts have been superseded.')]:
 add(k,y,t,a,technical[k],rights,'sources/'+k+'.pdf',n)
 for f in sorted(Path('refs/engineering').glob(k+'-*.jpg')):
  page=f.stem.split('-')[1];media.append(dict(local_file=str(f),source_id=k,source_url=technical[k]+'#page='+page))
cat='https://www.catalunyacristiana.cat/hemeroteca2/Catalunya_Cristiana_2301_20231112_cat.pdf'
add('CC2301',2023,'The four Evangelist sculptures · Catalunya Cristiana 2301, p. 15','Agustí Codinach (photos) / Catalunya Cristiana',cat+'#page=15',rights,'sources/Catalunya_Cristiana_2301.pdf','12 November 2023. Matching detail photos in refs/evangelists_source.jpg.')
media.append(dict(local_file='refs/evangelists_source.jpg',source_id='CC2301',source_url=cat+'#page=15'))
add('IEC-2019',2019,'La columna d’Antoni Gaudí per a la Sagrada Família · measured lower shafts','Jordi Faulí i Oller / Institut d’Estudis Catalans','https://publicacions.iec.cat/repository/pdf/00000331/00000093.pdf#page=29','Source under copyright. Local file is a table of dimensions and calculated rates.','data/columns.csv','PDF pp. 24–30 and 34. See data/columns.json for notes. The full text is linked online.')
hist={
1:(1882,'Villar’s original project elevation'),2:(1925,'Saint Barnabas and the other Nativity towers under construction'),3:(1958,'Gathering at the Nativity portal'),4:(1976,'Passion façade and its four bell towers'),5:('','Historic timber staging and a construction trench'),6:(2016,'West sacristy and its triangular openings'),7:(2018,'Cross above the Passion façade'),8:(2020,'The central towers overtake the bell towers'),9:(2021,'Work concentrated on the Marian tower'),10:(2021,'Blue mosaic on the Marian tower shaft'),11:(2021,'Twelve small stars on the Marian crown'),13:(2021,'The star of Mary in place'),14:(2021,'First official illumination of the Marian star'),15:(2022,'The Luke and Mark towers'),16:(2023,'The four Evangelists illuminated'),17:(2026,'The last arm of the cross in place'),18:(2026,'The Jesus tower dedication')}
reports=load('data/reports.json')
for f in sorted(Path('refs/details').glob('*.jpg')):
 slug=f.stem
 if slug in ('mary2_12','cross4'):continue
 key,_,v=slug.partition('_');imageid=int(v or 0);url=reports[key]
 if key=='mary2':
  year,name=hist[imageid]
  note='Year is the milestone on the official timeline. Exposure date unverified.' if year else 'The caption describes the timber scaffolds used through the mid-20th century. The photograph is undated.'
 else:
  s=read(f'data/church/{key}.txt')
  name=BeautifulSoup(read(f'data/church/{key}.html'),'html.parser').title.get_text(' ',strip=True).split(' - ')[0]
  date=datetime.strptime(re.search(r'Publish Date\s+(\d+/\d+/\d+)',s).group(1),'%m/%d/%y')
  year=date.year;note='Official news photograph. Publication date '+date.strftime('%Y-%m-%d')+'.'
  if v:name+=' · image '+str(imageid+1)
 add('news-'+slug,year,name,foundation,url,rights,f,note)
 media.append(dict(local_file=str(f),source_id='news-'+slug,source_url=load(f'data/church/{key}.json')[imageid]['url']))
for k in ['cross4','evAnniv']:
 t=read(f'data/church/{k}.txt')
 doc=BeautifulSoup(read(f'data/church/{k}.html'),'html.parser')
 date=datetime.strptime(re.search(r'Publish Date\s+(\d+/\d+/\d+)',t).group(1),'%m/%d/%y')
 add('news-'+k,date.year,doc.title.get_text(' ',strip=True).split(' - ')[0],foundation,reports[k],rights,'data/church/'+k+'.html','Official article, '+date.strftime('%Y-%m-%d')+'. No additional unique photo.')
r=load('data/commons/found.json')['Matthew']
add('commons-mt',2019,r['title'],r['author'],r['source'],r['license']+' · https://creativecommons.org/licenses/by-sa/4.0/',r['file'],'23 September. Study of a model displayed before installation of the actual pinnacle in 2023.')
osm='© OpenStreetMap contributors';odbl='ODbL 1.0 · https://www.openstreetmap.org/copyright'
add('osm',2026,'Sagrada Família block and its immediate context',osm,read('data/area_source.txt').strip(),odbl,'sources/area.osm','Source extract. Vertical dimensions in map tags can be obsolete.')
add('plan',2026,'Tower centres and outer site rings in metres',osm,'https://www.openstreetmap.org/relation/9194723',odbl,'data/plan.json','Geodesic transform from map data. Measured outer rings only. See refs/plan.png for the annotated plan. Glory is projected.')
scan=load('models/ICGC/registration.json')
icgc=scan['author']
icgc_rights='CC BY 4.0 · https://creativecommons.org/licenses/by/4.0/'
for tile in scan['sheets']:
 tid=tile['id']
 add('ICGC-'+tid,2022,'Territorial LiDAR v3.1 · sheet '+tid,icgc,tile['url'],icgc_rights,'models/ICGC/'+tid+'.npz','1 June 2022. Clipped to the basilica block. Local X and Y with source orthometric Z. Original sheet SHA-256 in registration.json.')
add('ICGC-aligned',2022,'LiDAR · Sagrada Família in architectural coordinates',icgc,scan['source_url'],icgc_rights,'models/ICGC/Sagrada_Familia_20220601_aligned.laz','Joined and clipped to 132 m square, rotated to the nave and offset to estimated floor height. XYZ and PLY alternatives and profiles are in the same directory. Read models/ICGC/README.md for uncertainties.')
add('ICGC-map',2022,'LiDAR · Sagrada Família in the local map frame',icgc,scan['source_url'],icgc_rights,'models/ICGC/Sagrada_Familia_20220601.laz','Same returns in the 44-degree plan frame with zero at the fitted street grade. See models/ICGC/registration.json.')
off=load('models/Offlined/meta.json')
add('model-offlined',2026,off['name']+' · OfflinedLandmarks3D','Álvaro C. Chulvi','https://github.com/Aruvaro-Chulvi/OfflinedLandmarks3D/tree/'+load('data/OfflinedLandmarks3D_tree.json')['sha']+'/models/Q48435','CC BY 4.0 · https://creativecommons.org/licenses/by/4.0/','models/Offlined/model.glb','46,437 triangles. Simplified reference for scale and location with a skirt below the model. Illustrated surfaces and incomplete interior.')
add('model-osm','','Sagrada Família · textured mesh in 3dmodelsosm','yopaseopor (repository)','https://github.com/yopaseopor/3dmodelsosm/blob/'+load('data/3dmodelsosm_tree.json')['sha']+'/src/models/ES_CAT_BCN_sagrada_familia.glb','Repository GPL 2.0. Mesh and imagery rights unverified. Exclude from production.','models/ES_CAT_BCN_sagrada_familia.glb','263,137 triangles, bundled aerial surfaces. Screened for reference only.')
models={
 '1101544':('CC BY 4.0 per catalogue','Student project, 6,596 triangles. Simplified outline.'),
 '2320260':('CC BY-SA 3.0','Rework of 505726, 42,732 faces. Simplified massing.'),
 '3143672':('CC BY-NC-SA 3.0 per packaged licence, archive indicates 4.0','Passion façade display model. Reference only.'),
 '3619249':('CC BY 3.0 per packaged licence, archive indicates 4.0','Cutaway, 26,290 faces. The original side-aisle column spacing is approximate.'),
 '3894430':('Conflicting upstream rights. Exclude from production.','The uploader credits MyMiniWorld. Compare https://www.myminifactory.com/object/57814 . The archive metadata alone is insufficient for adaptation.'),
 '4529197':('CC BY 4.0 per catalogue','Abstract recessed support block in a design collection. Unsuitable for accurate geometry.'),
 '505726':('CC BY-SA 3.0 per catalogue','2014 massing project. Includes DWG, 3DS, OBJ, SKP and STL formats. The 71,542 DWG face entities have smooth uninterrupted tower bodies.'),
 '5726984':('CC BY-NC-SA 4.0 per catalogue','Educational 6, 8, 10 and 12 point double-twist examples. Reference only.')}
for k,(lic,note)in models.items():
 r=load(f'models/{k}/reference.json');f='sources/'+k+'.zip'
 assert hashlib.sha1(Path(f).read_bytes()).hexdigest()==r['sha1']
 add('model-'+k,r['date'][:4],r['title'],r['creator'],'https://archive.org/details/thingiverse-'+k,lic,f,note+' Original listing https://www.thingiverse.com/thing:'+k)
add('metric-3619249',2019,'Scaled double-bay study and 14 modular parts','Joel Ristol (jristol), adapted for measurement','https://www.thingiverse.com/thing:3619249','CC BY 3.0 · https://creativecommons.org/licenses/by/3.0/ per packaged licence','models/metric/Double-bay.stl','The print bed and loose facets were removed. The model was reoriented, scaled in metres and split into wall, roof and support volumes. Placement and licence are in the same folder.')
csvout('index.csv',index)
csvout('data/photo_sources.csv',media)
csvout('data/hashes.csv',[dict(local_file=k,bytes=v[0],sha256=v[1]) for k,v in sorted(hashes.items())])
for r in media:assert Path(r['local_file']).is_file(),r
print(len(index),'entries,',len(set(r['source_url'].split('#')[0]for r in index)),'source URLs,',len(media),'photo records,',len(hashes),'checksums')
