from maps import *
from io import BytesIO
p=Path('files/CAT1668.jpg')
for dim in [7600,5600,4200]:
 data=cached(f'{base}/iiif/2/catalunya:1668/full/!{dim},{dim}/0/default.jpg',p)
 if not data:continue
 try:
  with Image.open(BytesIO(data)) as im:
   print(im.size,len(data));im.verify()
  result=dict(id='CAT1668',year='1933–1936',title='Barcelona · Sheet E4 · The temple and the Eixample grid',author='Ajuntament de Barcelona, Servicio Topográfico · Institut Cartogràfic i Geològic de Catalunya',source_url='https://cartotecadigital.icgc.cat/digital/collection/catalunya/id/1668/',license='CC BY 4.0',local_file=str(p),notes='Survey sheet E4, parent record 1686, scale 1:5000. The temple block lies left of centre, between Plaça de la Sagrada Família and Carrer de la Marina. The sheet shows the apse and Nativity work behind the boundary.')
  Path('private/district_catalog.json').write_text(json.dumps([result],ensure_ascii=False,indent=1));break
 except Exception as e:print(e)
