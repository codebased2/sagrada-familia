from dutch import *
from pathlib import Path
from catalog import read
def add():
 c=combine();existing={r['id']:r for r in read('dutch_catalog')}
 with requests.Session() as sess:
  sess.headers.update(HEAD)
  for key in ids:
   if key in existing:continue
   entry=c[key]; text=Path('private/'+key+'.html').read_text().replace('\\u0022','"').replace('\\','')
   original=re.search('"downloadURI":"(https://service.archief.nl/gaf/api/file/v1/original/[a-z0-9-]+)"',text)
   if not original or 'Nationaal Archief, CC0' not in text:print('No CC0 source',key,flush=True);continue
   refs=[original[1], original[1].replace('/original/','/default/')]
   for url in refs:
    try:
     print('Fetching',key,url,flush=True)
     response=sess.get(url,timeout=45)
     if response.status_code==429:print('Rate limited, retry after',response.headers.get('Retry-After'));return
     response.raise_for_status()
     data=response.content
     with Image.open(BytesIO(data)) as photo:
      print('Verified',key,photo.size,len(data),entry['size'],flush=True);photo.verify()
     fn='files/'+key+'.jpg'
     Path(fn).write_bytes(data)
     existing[key]=dict(id=key,title=Path(entry['filename']).stem,year='1957',author='Harry Pot / Anefo · Nationaal Archief, The Hague · 2.24.01.03',source_url='https://www.nationaalarchief.nl/onderzoeken/fotocollectie/'+entry['Credit'].split('/')[-1],license='CC0 1.0',local_file=fn,notes='Anefo negative from the 27 January 1957 Barcelona assignment.')
     Path('private/dutch_catalog.json').write_text(json.dumps(list(existing.values()),ensure_ascii=False,indent=1))
     break
    except Exception as e:
     print(type(e).__name__,str(e)[:150],flush=True)
     time.sleep(20.)
   if key!=ids[-1]:time.sleep(20.)
add()
