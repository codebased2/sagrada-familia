from archive_search import *
s=BeautifulSoup(open('meta/coac.html').read(),'html.parser')
rows=[]
for g in s.select('li.swiper-slide'):
 a=g.select_one('p.image img[src]')
 if not a or 'DigitalAsset' not in a.get('src','') or any(x[3]==a['src'] for x in rows):continue
 credit=g.select_one('p.footer-text')
 credit=credit.get_text(' ',strip=True) if credit else ''
 url=a['src'];j=g.get('data-swiper-slide-index',len(rows));rows.append((f'COAC{int(j):02d}',pages['coac'],credit,url))
def collect(exclude):
 pts=[]
 for n,src,credit,url in rows:
  if exclude(n,credit):continue
  file='previews/'+n+'.jpg'
  b=getf(url,file,maxb=4_000_000)
  if b:
   try:print(n,Image.open(BytesIO(b)).size,credit)
   except:continue
   pts.append(file)
  time.sleep(.53)
 if pts:contact(pts,'sheets/coac.jpg',col=5,w=290,h=286)
if __name__=='__main__':
 with open('meta/coac.csv','w') as h:csv.writer(h).writerows(rows)
 for x in rows:print(x[0],x[2][:110])
 paths=['https://d2prydcqrq5962.cloudfront.net/image/journal/article?img_id=1744181&t=1788941678274','https://exhibits.lib.ttu.edu/files/original/b210e07e50a37dc7196fd13e46b3dfc5043f8dd1.jpg','https://digital.library.unt.edu/ark:/67531/metadc2309091/m1/1/high_res/']
 others=[]
 for j,k in enumerate(['basilica','ttu','unt']):
  name='previews/'+k+'.jpg'
  b=getf(paths[j],name,maxb=7_000_000)
  if b:
   try:print(k,Image.open(BytesIO(b)).size)
   except:continue
   others.append(name)
 if others:contact(others,'sheets/others.jpg',col=len(others),w=450,h=540)
 collect(lambda n,c:'Canosa' not in c and 'Càtedra' not in c and 'Mas ' not in c)
