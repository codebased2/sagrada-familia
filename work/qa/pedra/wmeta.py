from look_around import *
from urllib.parse import urlencode
def tx(k):
 return BeautifulSoup(str(k['value']),'html.parser').get_text(" ",strip=True)
def mget(titles,path):
 p={'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size|sha1','titles':'|'.join('File:'+k for k in titles)}
 b=getf('https://commons.wikimedia.org/w/api.php?'+urlencode(p),path)
 if not b:return []
 data=json.loads(b)['query']['pages']
 out=[]
 for x in data.values():
  if not x.get('imageinfo'):continue
  a=x['imageinfo'][0]
  d={k:tx(v).split(' date QS:')[0] for k,v in a['extmetadata'].items() if k in ('DateTimeOriginal','Artist','LicenseShortName','LicenseUrl','ImageDescription','Credit','Attribution','UsageTerms','Restrictions')}
  row={**d,**{k:a[k] for k in ('size','width','height','sha1','url','descriptionurl')},'title':x['title'][5:],'id':x['pageid']}
  out.append(row)
 return out
if __name__=='__main__':
 titles=['Sf gp.jpg']+list(cands().values())+[catalog[str(n)]['title'] for n in [151714573,69767803,69767796,76779194,69767854,121206360,69767856,69767843,69767846,69767849]]
 out={}
 cn={t:n for n,t in cands().items()}
 for j in range(0,len(titles),15):
  rows=mget(titles[j:j+15],f'meta/extra{j}.json')
  for r in rows:
   k=cn.get(r['title'],str(r['id']))
   print(k,r['id'],r.get('LicenseShortName',''),r.get('Artist','')[:36],r['width'],r['height'],r['title'][:43])
   out[k]=r
  time.sleep(2)
 Path('meta/all_commons.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
