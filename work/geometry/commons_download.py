from pathlib import Path
import json, requests,bs4,re
from urllib.parse import unquote
from PIL import Image
from commons import ua
from sheet import createsheet
chosen={
'Matthew':'Pinacle_of_the_St_Matthew_tower_-_Sagrada_Familia.jpg',
'John':'Pinacle_of_the_St_John_Tower_-_Sagrada_Familia.jpg',
'Mark':'SF_-_Torre_Sant_Marc.jpg',
'Luke':'SF_-_Torre_Sant_Lluc.jpg',
'MarkHead':'SF_-_Sant_Marc.jpg',
'LukeHead':'SF_-_Sant_Lluc.jpg'
}
allrows={}
for k,name in chosen.items():
 try:
  p=Path('data/commons')/(k+'.html')
  u='https://commons.wikimedia.org/wiki/File:'+name
  if not p.exists():
   r=requests.get(u,headers=ua,timeout=30)
   if r.status_code==429: print('rate, pausing');break
   if r.status_code!=200:print(k,r.status_code);continue
   p.write_bytes(r.content)
  s=bs4.BeautifulSoup(p.read_bytes(),'html.parser')
  author=s.select_one('#fileinfotpl_aut');author=author.find_next_sibling('td').get_text(' ',strip=True) if author else ''
  date=s.select_one('#fileinfotpl_date');date=date.find_next_sibling('td').get_text(' ',strip=True)[:10] if date else ''
  lic=s.select_one('.licensetpl_short');lic=lic.get_text(strip=True)if lic else ''
  source=s.select_one('.fullImageLink a')['href']
  f=Path('refs/commons')/(k+'.jpg')
  if not f.exists():
   r=requests.get(source,headers=ua,timeout=60)
   if r.status_code==429: print('rate, pausing');break
   if r.status_code!=200:print(k,r.status_code);continue
   f.write_bytes(r.content)
  print(k,author,date,lic,Image.open(f).size)
  allrows[k]=dict(title=unquote(name).replace('_',' '),source=u,file=str(f),license=lic,author=author,date=date,url=source)
 except Exception as ex:print(k,type(ex),str(ex)[:120])
Path('data/commons/found.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2))
createsheet(sorted(Path('refs/commons').glob('*.jpg')),'refs/commons.jpg',3,390,420)
