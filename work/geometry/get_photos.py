import requests,bs4,concurrent.futures as cf,io,json,re
from pathlib import Path
from PIL import Image
from urllib.parse import urljoin
def fetch(item):
 id,url=item
 p=Path('data/church')/(id+'.html')
 if id=='panel5':return
 if not p.exists():
  r=requests.get(url,timeout=16)
  if r.status_code!=200:print(id,r.status_code);return
  p.write_bytes(r.content)
 soup=bs4.BeautifulSoup(p.read_bytes(),'html.parser')
 print(id,(soup.title.get_text(' ',strip=True) if soup.title else '')[:60],len(soup.select('img')),len(soup.select('[style*="background-image"]')))
 imgs=[]
 for el in soup.select('img,meta[property="og:image"],[style*="background-image"]'):
  u=el.get('data-src',el.get('src',el.get('content','')))
  if not u:
   m=re.search(r'url\(([^\)]+)\)',el.get('style',''))
   if m:u=m.group(1).strip("'\x22")
  if not u:continue
  if u.endswith('.svg')or u.startswith('data:') or any(f in u for f in ('language','/avatar','logo','cookie','/image/user','lang_','wordpress.org','/theme/','/o/','/captcha','icon-','gstatic')):continue
  u=urljoin(url,u)
  if u not in [j['url'] for j in imgs]:imgs.append(dict(url=u,alt=el.get('alt','')[:132]))
 (Path('data/church')/(id+'.json')).write_text(json.dumps(imgs,indent=1,ensure_ascii=False))
 (Path('data/church')/(id+'.txt')).write_text(soup.get_text(' ',strip=True))
with cf.ThreadPoolExecutor(3) as p:list(p.map(fetch,json.load(open('data/reports.json')).items()))
