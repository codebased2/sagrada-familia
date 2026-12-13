from bs4 import BeautifulSoup
import requests,struct,json
from pathlib import Path
s=BeautifulSoup(Path('data/lidar_index.html').read_text(),'html.parser')
files=[(t['href'].split('full1km')[-1].split('-')[0],'https://datacloud.icgc.cat'+t['href'],int(t.previous_sibling.strip()))for t in s.find_all('a',href=True) if any(x in t['href'] for x in ('430583','431583','430584','431584'))]
def probe(record):
 k,url,size=record
 with requests.get(url,headers={'Range':'bytes=0-2047'},stream=True,timeout=19)as r:
  data=next(r.iter_content(2048))
  print(k,size,r.status_code,r.headers.get('Content-Range'),r.headers.get('Content-Length'),data[:4],flush=True)
  if not data.startswith(b'LASF'):return
  vals=struct.unpack_from('<6d',data,179)
  print(vals,data[104],struct.unpack_from('<I',data,107)[0],flush=True)
  return {'id':k,'url':url,'size':size,'extents':vals}
if __name__=='__main__':
 vals=[]
 for x in files:
  r=probe(x)
  if not r:continue
  east,west,north,south,*_=r['extents']
  if south<4583889.7<north:vals.append(r)
  if len(vals)==2:break
 Path('data/lidar_urls.json').write_text(json.dumps(vals,indent=2))
