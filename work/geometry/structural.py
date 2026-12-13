import requests, json, io, pymupdf as p
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from sheet import createsheet
candidates={
 'Jordi_Fauli':'https://cdn1.racba.org/2024/10/Jordi-Fauli.pdf',
 'Ingenia81':'https://www.ingenia.org.uk/media/y5olkryr/ingenia-81-spreads.pdf',
 'Sophia_Kuhn':'https://ethz.ch/content/dam/ethz/special-interest/baug/ifb/ifb-dam/homepage-IfB/Education/msc_courses/msc-science-of-glass-stone-in-construction/documents/Microproject_Sophia_Kuhn_report.pdf'}
Path('data/structural.json').write_text(json.dumps(candidates,indent=2))
out=Path('refs/engineering');out.mkdir(exist_ok=True)
def pull(row):
 k,url=row
 f=Path('sources/'+k+'.pdf')
 if not f.exists():
  r=requests.get(url,timeout=60)
  if not r.ok or not r.content.startswith(b'%PDF'):print(k,r.status_code);return
  f.write_bytes(r.content)
 doc=p.open(f)
 print(k,len(doc),f.stat().st_size)
 texts=[]
 for page in doc:
  n=page.number+1; text=page.get_text();texts.append(text)
  if k=='Ingenia81' and not 8<n<12:continue
  if k=='Jordi_Fauli' and n>80:continue
  for i,im in enumerate(page.get_images()):
   if min(im[2:4])<120 or max(im[2:4])<340:continue
   ii=doc.extract_image(im[0]); original=Image.open(io.BytesIO(ii['image'])).convert('RGB');original.thumbnail((2300,2300));original.save(out/f'{k}-{n}-{i}.jpg',quality=94)
 Path('data/'+k+'.txt').write_text('\n\f\n'.join(texts))
with ThreadPoolExecutor(2) as p1:list(p1.map(pull,candidates.items()))
files=sorted(out.glob('*.jpg'))
for i in range(0,len(files),24):createsheet(files[i:i+24],f'refs/engineering-{i}.jpg',4,345,213)
