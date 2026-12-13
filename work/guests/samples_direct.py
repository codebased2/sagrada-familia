from pathlib import Path
import requests,bs4,hashlib,json
from urllib.parse import urljoin,urlsplit
p=Path('guests/samples');p.mkdir(exist_ok=True)
host='https://renderpeople.com/free-3d-people/'
s=requests.Session()
s.headers['User-Agent']='CasaDeLlum/1.0 (architectural visualisation)'
def get(src):
 r=s.get(src,timeout=27);r.raise_for_status()
 print('Page',r.status_code,r.headers.get('Date'));return bs4.BeautifulSoup(r.content,'html.parser')
def dl(item,name,origin=host):
 r=s.get(urljoin(origin,item),headers={'Referer':origin},timeout=36,stream=True)
 print(name,urlsplit(r.url).path,r.status_code,r.headers.get('content-type'),r.headers.get('content-length'))
 if r.status_code!=200:return
 if 'html' in r.headers.get('content-type',''):
    doc=bs4.BeautifulSoup(r.content,'html.parser')
    print(doc.title.string if doc.title else '', (' '.join(doc.stripped_strings))[:153])
    print([(a.get('name'),a.get('action','')[:44]) for a in doc.select("form")][:4])
 elif int(r.headers.get('content-length','0'))<590e6:
    dst=(p/(name+'.zip'))
    with dst.open('wb') as f:
        for b in r.iter_content(131072):f.write(b)
    info=dict(sha256=hashlib.file_digest(dst.open('rb'),'sha256').hexdigest(),source=origin)
    dst.with_suffix('.json').write_text(json.dumps(info,indent=1))
    print(dst,dst.stat().st_size)
if __name__=='__main__':
 doc=get(host)
 els=doc.select('a[href*="rp_dl"]')
 print(len(els),'links')
 for a in els:
    t=' '.join(a.stripped_strings) or str(a.select_one('img'))
    if 'blender' in t.lower():
       dl(a['href'],'posed');break
