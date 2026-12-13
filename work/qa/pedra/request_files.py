from pathlib import Path
import hashlib, json, csv, requests, time, sys, os, itertools, random
from urllib.parse import quote, unquote
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw,ImageFont
import re
from io import BytesIO
home=Path('.')
for sub in ('meta','previews','sources','sheets'):Path(sub).mkdir(exist_ok=True)
def getf(url,file=None,maxb=44_000_000,timeout=25,quiet=False):
 if not file:file='meta/'+hashlib.sha1(url.encode()).hexdigest()[:16]
 p=Path(file)
 if p.exists():return p.read_bytes()
 size=0
 status=0
 out=None
 try:
  with requests.get(url,headers={'User-Agent':'CasaLlum/1.0 (historical architecture reference research; python requests)'},timeout=timeout,stream=True) as r:
   status=r.status_code
   if r.ok and int(r.headers.get('Content-Length','0'))<maxb:
    b=BytesIO()
    for buf in r.iter_content(16384):
     size+=len(buf)
     if size>maxb: raise ValueError('Over limit')
     b.write(buf)
    out=b.getvalue()
    p.write_bytes(out)
 except Exception as e:
  print(type(e).__name__,url[:120], flush=True)
 with open('traffic.tsv','a') as h:h.write(f'{size}\t{status}\t{file}\t{url}\n')
 if not quiet or not out:print(size,status,file,url[:100],flush=True)
 if status==429:raise RuntimeError('Limit '+str(r.headers.get('Retry-After','60')))
 return out
def geturl(title,size=0):
 title=title.replace(' ','_')
 h=hashlib.md5(title.encode()).hexdigest()
 quote_title=quote(title, safe="(),!'$=:@~*-._")
 u='https://upload.wikimedia.org/wikipedia/commons/'
 t=f'{h[0]}/{h[:2]}/{quote_title}'
 return u+(f'thumb/{t}/{size}px-{quote_title}' if size else t)
def contact(paths,dest,col=5,w=260,h=252,captions=None):
 im=Image.new('RGB',(w*col,h*((len(paths)+col-1)//col)),(25,25,25));d=ImageDraw.Draw(im)
 for i,p in enumerate(paths):
  with Image.open(p) as a:
   a.draft('RGB',(w,h));a.thumbnail((w-4,h-20))
   x=(i%col)*w;y=(i//col)*h
   im.paste(a,(x+(w-a.width)//2,y+3));d.text((x+5,y+h-17),str(captions[i]) if captions else Path(p).stem,fill=(255,255,255))
 im.save(dest,quality=91)
catalog={x['id']:x for x in csv.DictReader(open('../../../outputs/Research/Modern/further_references.csv'))}
if __name__=='__main__':
 for i,url in enumerate(('https://vimac.upc.edu/ca/projectes/aixecaments/arquitectonic','https://www.upc.edu/en/press-room/news/the-nativity-facade-of-the-sagrada-familia-in-3d','https://cit.upc.edu/en/portfolio-item/sagrada_familia_3d/','https://vimac.upc.edu/ca/projectes/complets/sagrada-familia')):
  out=getf(url,'meta/vimac%d.html'%i)
  if out:
   s=BeautifulSoup(out,'html.parser');print('\n'.join(str(a.get('src') or a.get('href')) for a in s.select('a,img') if any(t in str(a).lower() for t in ['sagrada','família','aixecament','naixament','façana']))[:3500])
 for sz in (250,500):
  url=geturl(catalog['121206325']['title'],sz)
  getf(url,'previews/t'+str(sz)+'.jpg')
