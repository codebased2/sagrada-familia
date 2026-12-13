import requests,bs4,os,subprocess,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
p=bs4.BeautifulSoup(open('sources/booklets.html'),'html.parser')
links=['https://sagradafamilia.org'+a.get('href').replace('+','%2B') for a in p.find_all('a') if 'pdf/' in a.get('href','')]
Path('data/booklets.json').write_text(json.dumps(links,indent=1))
def get(row):
 n,url=row
 target=Path(f'sources/F{n:02}.pdf')
 if not target.is_file():
  r=requests.get(url,timeout=45)
  if not r.content.startswith(b'%PDF'): print('bad',url,r.status_code); return
  target.write_bytes(r.content)
 subprocess.check_call(['pdftotext','-layout',str(target),f'data/F{n:02}.txt'])
 print(target,target.stat().st_size)
with ThreadPoolExecutor(3) as pool:list(pool.map(get,enumerate(links,1)))
