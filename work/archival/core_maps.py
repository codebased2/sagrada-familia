from maps import *
from io import BytesIO
r=[]
for i in (2442,2444):
 u=f'{base}/iiif/2/catalunya:{i}/full/!5600,5600/0/default.jpg';dest=f'files/CAT{i}.jpg'
 d=cached(u,dest)
 if not d:continue
 with Image.open(BytesIO(d)) as img:print(i,img.size,len(d));img.verify()
 r.append(dict(id='CAT'+str(i),year='1903',title=f'Plano de Barcelona · Sheet {i-2436} of 12',author='Ajuntament Constitucional de Barcelona · P. Serrallonga · Lit. Henrich y Cª · Institut Cartogràfic i Geològic de Catalunya',source_url=f'https://cartotecadigital.icgc.cat/digital/collection/catalunya/id/2457/rec/1',license='CC BY 4.0',local_file=dest,notes=f'Municipal plan printed at 1:5000. Parent record 2457, sheet {i-2436} of 12 (leaf ID {i}).'))
Path('private/atlas_catalog.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
