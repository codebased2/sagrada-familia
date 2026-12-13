from chronolist import *
from urllib.parse import quote
from collections import Counter
from hashlib import sha1
def fid(url):
 return 'SF'+sha1(url.encode('utf8')).hexdigest()[:9].upper()
def path(u):
 return Path('private/1963.html') if 'Fachada%20de%20la%20Pasion%20-%201963.html' in u else Path('private/chronology')/(fid(u)+'.html')
def items():
 return json.loads(Path('private/chronolist.json').read_bytes())
def harvest():
 Path('private/chronology').mkdir(exist_ok=True)
 s=requests.Session();s.headers.update(HEAD)
 selected=sorted(items(),key=lambda r:(not(1930<=int(r['year'])<=1985),r['year'],r['path']))
 for i,r in enumerate(selected):
  u=r['source_url']
  p=path(u)
  if p.exists():continue
  time.sleep(4.0)
  try:
   res=s.get(u,timeout=20)
   if res.status_code in (403,429):
    print('Waiting for service',res.status_code,res.headers.get('Retry-After'),flush=True);return
   if res.status_code!=200:print('missing',res.status_code,u,flush=True);continue
   if len(res.content)>2000000:print('Unexpected',len(res.content));continue
   p.write_bytes(res.content)
   if i%12==0:print(i,r['year'],r['path'],flush=True)
  except Exception as e:print('Error',type(e).__name__,u,flush=True);time.sleep(6)
def scan():
 ls=[]
 for r in items():
  u=r['source_url']
  p=path(u)
  if not p.exists():continue
  s=BeautifulSoup(p.read_bytes(),'html.parser')
  if not s.title:continue
  title=s.title.get_text(' ',strip=True).strip().split('. Templo')[0]
  plain=' '.join(s.get_text(' ',strip=True).split())
  links=[urljoin(u,a['href']) for a in s.select('a[href]') if re.search(r'\.jpe?g$',a['href'],re.I)]
  thumbs=[urljoin(u,a['src']) for a in s.select('img[src]') if re.search(r'\.jpe?g$',a['src'],re.I)]
  ls.append({**r,'id':fid(u),'title':title,'credit':plain[-230:],'photos':links,'thumbs':thumbs})
 return ls
if __name__=='__main__':
 harvest()
 out=scan()
 Path('private/chrono_records.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
 print(len(out),'links validated',flush=True)
