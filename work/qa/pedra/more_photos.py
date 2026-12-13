from request_files import *
if __name__=='__main__':
 for j,cat in enumerate(('General views of the Nativity Facade','Nativity Facade','Nativity facade towers','Portal of Charity','Portal of Faith','Portal of Hope','Historical images')):
  url='https://commons.wikimedia.org/wiki/Category:'+quote((cat+' of the Sagrada Família').replace(' ','_'))
  data=getf(url,'meta/cat%d.html'%j)
  if not data:continue
  s=BeautifulSoup(data,'html.parser');items=[]
  for g in s.select('li.gallerybox'):
   a=g.select_one('.gallerytext a[href*="File:"]')
   if not a:continue
   title=unquote(a.get('href').split('File:')[-1]).replace('_',' ')
   if any(r['title']==title for r in catalog.values()):continue
   ds=re.search(r'([\d,]+)\s*×\s*([\d,]+)',g.get_text(strip=True))
   if not ds:continue
   w,h=[int(t.replace(',','')) for t in ds.groups()]
   if min(w,h)<1480 and j<6:continue
   row=[w*h,w,h,title];items.append(row)
  items.sort(reverse=True)
  with open('meta/cat%d.csv'%j,'w') as fp:csv.writer(fp).writerows(items)
  print(j,cat,len(items),len(s.select('li.gallerybox')))
  for row in items[:15]:print(*row[1:])
  time.sleep(1.5)
