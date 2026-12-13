from bs4 import BeautifulSoup
import requests,sys
from pathlib import Path
from urllib.parse import urlparse
p=Path(__file__).resolve().parent
s=BeautifulSoup((p/'page.html').read_bytes(),'html.parser')
for key in sys.argv[1:]:
 kind={'animate':'4c7ba82a','rig':'e1ff8de1','pose':'2474e16d','classic':'b2b1d7da'}[key]
 target=s.select_one('.eluid'+kind)
 for t in target.select('a[href]'):
  choice=(' '.join(t.stripped_strings) or (t.find('img')['src'].split('/')[-1] if t.find('img') else '')).lower()
  if 'blender' in choice or ('fbx' in choice and key in ('animate','rig')):
    resp=requests.get(t['href'],headers={'Referer':'https://renderpeople.com/free-3d-people/'},timeout=60,stream=True)
    print(key,choice,resp.status_code,resp.headers.get('content-type'),resp.headers.get('content-length'),urlparse(resp.url).hostname,flush=True)
    if resp.status_code==200 and 'text/html' not in resp.headers.get('content-type','') and int(resp.headers.get('content-length',0))<700e6:
     file=p/f'{key}.zip'
     with file.open('wb') as out:
      for block in resp.iter_content(chunk_size=131072):out.write(block)
     print('Wrote',file,file.stat().st_size)
    resp.close()
    break
