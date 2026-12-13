from photochronology import *
import re,json
def chronology():
 root=soup('FotoCronologia.html','photo-chrono.html')
 links=[]
 for tag in root.select('area[title][href^="FotoCronologia"]'):
  yr=tag['title'][:4]
  doc=soup(tag['href'],'dossier.html' if yr=='1960' else 'era-'+yr+'.html')
  if not doc:continue
  n=0
  for a in doc.select('a[href]'):
   label=a.get_text(' ',strip=True)
   if not re.match(r'^(18|19|20)\d\d$',label) or int(label)>2009:continue
   url=urljoin(base,a['href'])
   if not url.startswith(base+'Vista'):continue
   path=unquote(a['href'])
   links.append(dict(year=label,path=path,source_url=url))
   n+=1
  print(yr,n,flush=True)
 Path('private/chronolist.json').write_text(json.dumps(links,ensure_ascii=False,indent=1))
if __name__=='__main__':chronology()
