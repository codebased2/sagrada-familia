import requests, json, csv, time, re, urllib.parse, warnings, hashlib, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning
warnings.simplefilter("ignore", MarkupResemblesLocatorWarning)
HEAD={'User-agent':'SagradaChronology/1.0 (individual visual history study; Wikimedia Commons references)'}
def get(url):
 for t in range(3):
  try:
   r=requests.get(url,headers=HEAD,timeout=45)
   if r.status_code in (429,502,503,504):time.sleep(max(4*(t+1),int(r.headers.get('Retry-After',4*(t+1)))));continue
   r.raise_for_status()
   return r.content
  except Exception as e: print(e,flush=True);time.sleep(3+4*t)
 raise ValueError(url)
def cat(name,sub='file',query=None):
 key='private/'+name.replace('/','_')+'_'+sub+'.json'
 if not Path(key).exists():
  params=dict(action='query',generator='categorymembers',gcmtitle='Category:'+name,gcmtype=sub,gcmlimit=400,prop='imageinfo',iiprop='url|extmetadata|size',format='json') if not query else query
  data=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params))
  Path(key).write_bytes(data)
 return list(json.load(open(key)).get('query',{}).get('pages',{}).values())
def tx(k):return BeautifulSoup(str(k['value']),'html.parser').get_text(" ",strip=True)
def meta(a):
 b=a['imageinfo'][0];d={k:tx(v).split(' date QS:')[0] for k,v in b['extmetadata'].items() if k in ('DateTimeOriginal','Artist','LicenseShortName','LicenseUrl','ImageDescription','Credit','Attribution')}
 return {**d,'id':'W'+str(a['pageid']),'filename':a['title'][5:],'size':b['size'],'width':b['width'],'height':b['height'],'url':b['url'],'page':b['descriptionurl']}
def save(r):
 path=Path('files')/(r['id']+Path(r['filename']).suffix.lower())
 try:
  if not path.exists():
   time.sleep(5)
   data=get(r['url'])
   path.write_bytes(data)
  with Image.open(path) as i:
   i.verify()
  assert path.stat().st_size>1000
  print(path,path.stat().st_size,flush=True)
 except Exception as e:
  print("failed",path,e,flush=True)
def initial():
 ca=list(json.load(open('private/commons_api'))['query']['pages'].values())
 exc={198715393,21537636,69639423,4089755}
 me=[meta(a) for a in ca if a['pageid'] not in exc]
 me.sort(key=lambda r:(0 if r['id'] in ('W139648442','W111386371','W109758727','W109758732','W111385312','W39093579','W110930644','W123595297','W5408038','W50743801','W68075684') else 1,r['size']))
 Path('private/historical.json').write_text(json.dumps(me,ensure_ascii=False,indent=1))
 print(len(me),sum(r['size'] for r in me),flush=True)
 with ThreadPoolExecutor(1) as e:list(e.map(save,me))
if __name__=='__main__':initial()
