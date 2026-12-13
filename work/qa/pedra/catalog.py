"""Record exact local input paths, source links, digests, credits and derivative status."""
from projectset import *
import re
from collections import defaultdict
dest=ROOT/'delivery'
allf=json.load(open('meta/all_commons.json'))
nmeta={str(v['id']):v for v in allf.values()}
nmeta2={r['id']:r for r in csv.DictReader(open('../../../outputs/Research/Modern/provenance.csv'))}
nmeta3={r['id']:r for r in csv.DictReader(open('../../../outputs/Research/Modern/further_references.csv'))}
urls={row[2]:row[3] for row in csv.reader(open('traffic.tsv'),delimiter='\t') if row[1]=='200'}
coac={d[0]:d[1:] for d in csv.reader(open('meta/coac.csv'))}
def writecsv(file,rows):
 with open(file,'w',encoding='utf-8') as g:
  w=csv.DictWriter(g,fieldnames=list(dict.fromkeys(k for row in rows for k in row.keys())))
  w.writeheader();w.writerows(rows)
def info(p):
 d=Image.open(p)
 return dict(local_file=os.path.relpath(p,ROOT),local_width=d.width,local_height=d.height,bytes=p.stat().st_size,sha1_local=sha(p),url_for_local_bytes=urls.get(str(p),''))
def archive(p):
 name=p.stem
 d=info(p)
 if name.startswith('COAC'):
  page,credit,url=next(row for row in coac.values() if row[-1]==d['url_for_local_bytes']);statement='COAC web reproduction. Rights attributed or undetermined. Study only.'
  if not credit:credit='Arquitectura Catalana, COAC gallery. Individual credit unavailable in extracted caption.'
  if d['url_for_local_bytes']!=url:print('check COAC url',p)
 elif name.startswith('upc'):
  page=urls['meta/vimac1.html'];credit='Universitat Politècnica de Catalunya, VIMAC. 3D survey project presentation.'
  statement='Presentation image. No separate open image licence verified. Study only.'
 elif name=='uttu' or name=='ttu':
  page=urls['meta/ttu.html'];credit='© Javier Gomez, Texas Tech University Libraries. Arch Design Images, La Sagrada Familia, item 40647.'
  statement='Permission required by archive for publication. Study only.'
 elif name=='unt':
  page=urls['meta/unt.html'];credit='Photographer unknown, 1969. UNT Music Library, George Bragg collection, BRAGG_029_0060.'
  statement='No open licence established. Study only.'
 elif name=='basilica':
  page=urls['meta/basilica.html'];credit='Sagrada Família official gallery. Photographer not confirmed.'
  statement='No open licence established. Study only.'
 else:raise KeyError(name)
 d.update(credit=credit,source_page=page,rights=statement)
 return d
def source_record(p):
 n=p.stem
 if n in ('Sf_gp','sfgp-lg','sfgp'):n='11336589'
 elif n=='t250':n='121206325'
 elif n in allf:n=str(allf[n]['id'])
 d=info(p)
 name='Sf_gp' if n=='11336589' else n
 group=(direct|study)
 selected=name in group and os.path.relpath(source(name),ROOT)==d['local_file']
 desc=group[name][1] if selected else ''
 use='UV residual' if selected and name in direct else ('Calibration check only' if selected else 'Visual research only')
 if n in nmeta:
  a=nmeta[n]
  rec=dict(commons_page_id=n,title=a['title'],author=a.get('Artist',''),credit=a.get('Credit',''),source_url=a['descriptionurl'],license=a['LicenseShortName'],license_url=a.get('LicenseUrl',''),date_given=a.get('DateTimeOriginal',''),published_width=a['width'],published_height=a['height'],original_sha1=a['sha1'])
 else:
  a=nmeta2.get(n) or nmeta3[n]
  rec=dict(commons_page_id=n,title=a['title'],author=a['author'],credit=a.get('credit',''),source_url=a['source_url'],license=a['license'],license_url=a['license_url'],date_given=a.get('date',a['year']),published_width=int(a['width']),published_height=int(a['height']),original_sha1=a.get('sha1',''))
  if not d['url_for_local_bytes']:d['url_for_local_bytes']=a.get('url','')
 if d['sha1_local']==rec['original_sha1']:kind='Original verified by SHA-1'
 elif '/thumb/' in d['url_for_local_bytes']:kind='Published Wikimedia thumbnail'
 else:kind='Unverified local copy'
 if name=='Sf_gp':desc=('EXIF 2010-08-12, Commons gives 2010-08-30. '+desc).strip()
 return dict(use=use,kind=kind,**d,**rec,notes=desc)
def produce():
 rows=[];arch=[]
 for p in [*sorted(Path('sources').glob('*.jpg')),*sorted(Path('masters').glob('*.jpg')),*sorted(Path('previews').glob('*.jpg'))]:
  n=p.stem
  if n.startswith('COAC') or n.startswith('upc') or n in ('ttu','unt','basilica'):arch.append(archive(p))
  else:rows.append(source_record(p))
 for n in direct|study:
  if not source(n).resolve().is_relative_to(ROOT):rows.append(source_record(source(n)))
 items=[a for a in rows if a['use']=='UV residual']
 assert len(items)==len(direct)
 assert all(a['kind']!='Unverified local copy' and a['license'] in ('CC0','CC BY 2.0','CC BY 3.0','CC BY 4.0') for a in items)
 rows.sort(key=lambda a:(0 if a['use']=='UV residual' else 1 if 'Calibration' in a['use'] else 2,a['author'],a['title']))
 writecsv(dest/'sources.csv',rows);writecsv(dest/'archives.csv',arch)
 writecsv(dest/'detail_sources.csv',[a for a in rows if a['use']=='UV residual'])
 credits=['# Nativity façade surface credits','','The base mesh, UV layout and base photographs derive from [Sagrada Família: Nativity Facade](https://sketchfab.com/3d-models/sagrada-familia-nativity-facade-3af286db94cf4caf81aa4d2b30728ab0) by [9of9](https://sketchfab.com/9of9), Sketchfab, November 2017, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The survey was aligned to local axes and used to measure camera positions, assess visibility and map detail on the surviving triangles. The host film supplies lighting and date-specific geometry.','','Camera alignment also uses the [ICGC Territorial LiDAR, third coverage](https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-elevations/Territorial-LiDAR) by the Institut Cartogràfic i Geològic de Catalunya, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Local registration and tower-height controls come from the production survey.','','The following photographs contributed to the eight detail maps. Each was converted to a fine-scale luminance residual, projected onto visible triangles and combined with other views. Source links point to the individual Wikimedia Commons records.','','| Photographer | Photograph | Licence |','| --- | --- | --- |']
 for a in rows:
  if a['use']!='UV residual':continue
  author=a['author']+(' · [Life in Megapixels](http://lifeinmegapixels.com)' if a['commons_page_id']=='11336589' else '')
  url=a['source_url'].replace('(','%28').replace(')','%29')
  credits.append(f"| {author} | [{a['title']}]({url}) | [{a['license']}]({a['license_url']}) |")
 credits+=['','The source records document the licences supplied for each photograph. They do not establish separate clearance for every object or underlying artwork depicted. Historical gallery previews, comparison pictures and ShareAlike photographs were excluded from the detail maps.']
 (dest/'CREDITS.md').write_text('\n'.join(credits)+'\n',encoding='utf-8')
 print('catalogued',len(rows),'Wikimedia files,',len(items),'mapped inputs,',len(arch),'institutional study files')
 for d in rows:
  if d['kind']=='Unverified local copy' or not d['author'] or not d['license_url']: print('review',d['local_file'],d['kind'],d['author'],d['license'],d['source_url'])
if __name__=='__main__':produce()
