import os,sys,csv,json,re
from pathlib import Path
r=Path('qa/mirada')
p=Path('qa/pedra')
dest=[]
def record(item):
 item['i']=669+len(dest)
 assert Path(item['file']).is_file()
 item['open']=False
 dest.append(item)
def read(n):return list(csv.DictReader((p/'delivery'/n).with_suffix('.csv').open()))
def desc(x):return str(x.resolve())
seen=set()
for d in read('sources'):
 key=d['commons_page_id']
 if key in seen:continue
 seen.add(key)
 year=re.search(r'\b(?:19|20)\d{2}\b',d['date_given'])
 usage={'UV residual':'Projected onto the Nativity façade to recover fine stone detail.','Visual research only':'Visual reference for the façade study.','Calibration check only':'Used to check the camera alignment.'}[d['use']]
 record(dict(file=desc(p/d['local_file']),id=key,title=d['title'],author=d['author'],year=year[0] if year else 'Undated',license=d['license'],source_url=d['source_url'],notes=usage))
assert len(dest)==77
for d in read('archives'):
 fn=Path(d['local_file']).stem
 name='Temple Expiatori de la Sagrada Família' if fn.startswith('COAC') else 'Nativity façade survey' if fn.startswith('upc') else 'Sagrada Família'
 record(dict(file=desc(p/d['local_file']),id=fn,title=name,author=d['credit'],year='1969' if fn=='unt' else 'Undated',license=d['rights'],source_url=d['source_page'],notes='Institutional reference for the façade study.'))
assert len(dest)==131
v=Path('../outputs/Research/Survey')
for i in ['roof_plan','nativity','passion','bell_towers','central_towers','mary','nave','walls','east_wall','west_wall','buttresses','apse_plan','apse_sections','chapel_roofs','apse']:
 f=v/'Figures'/(i+'.png')
 record(dict(file=desc(f),id='LiDAR '+i,title=i.replace('_',' ').capitalize(),author='Institut Cartogràfic i Geològic de Catalunya (ICGC). Site analysis for Casa de Llum.',year='1 June 2022',license='ICGC Territorial LiDAR v3.1, sheets 430583 and 431583. CC BY 4.0. https://creativecommons.org/licenses/by/4.0/',source_url='https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-LiDAR',notes='The two survey sheets were joined, clipped and aligned to the church to measure the structure. This diagram shows a study derived from those points.'))
assert len(dest)==146
(r/'pedra.json').write_text(json.dumps(dest,ensure_ascii=False))
print(len(dest),sum(x['notes'].startswith('Projected') for x in dest))
