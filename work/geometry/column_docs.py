from pathlib import Path
import requests,json
import pymupdf as p
s=["https://publicacions.iec.cat/repository/pdf/00000331/00000093.pdf","https://publicacions.iec.cat/repository/pdf/00000524/00000042.pdf"]
for idx,url in enumerate(s,1):
 k='IEC'+str(idx)
 f=Path(f'sources/{k}.pdf')
 if not f.exists():
  r=requests.get(url,timeout=16)
  print(k,r.status_code,len(r.content))
  if r.content.startswith(b'%PDF'):f.write_bytes(r.content)
  else: continue
 Path('data/'+k+'.url').write_text(url)
 d=p.open(str(f))
 txt=[page.get_text()for page in d]
 Path('data/'+k+'.txt').write_text('\n\f\n'.join(txt))
 print(k,len(d),' '.join(' '.join(txt[:4]).split())[:450])
 for i,t in enumerate(txt):
  if any(a in t for a in ['11,25','97,4','5,62','22,5 graus']):
   print('page',i+1,' '.join(t.split())[:440])
