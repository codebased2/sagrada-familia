from acquire import *
from mdc_collect import cached
def pointer(key):
 r=combine()[key];uid=r['Credit'].split('/')[-1];u='https://hdl.handle.net/10648/'+uid
 p=Path('private/'+key+'.html')
 if not p.exists():
  resp=requests.get(u,headers=HEAD,timeout=18)
  print(resp.status_code,resp.url,resp.headers.get('Content-Type'),len(resp.content))
  if resp.status_code!=200:return
  p.write_bytes(resp.content)
 soup=BeautifulSoup(p.read_bytes(),'html.parser')
 print(soup.get_text(' ',strip=True)[:490])
 for element in soup.select('[href],[src],[content]'):
  s=str(element.get('href',element.get('src',element.get('content'))))
  if re.search('download|jpg|iiif|manifest|image|foto/',s,re.I):print(s[:320])
if __name__=='__main__':pointer('W68075684')
