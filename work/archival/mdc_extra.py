from mdc_collect import *
from collections import Counter
u=base+'/digital/api/search/searchterm/Sagrada%20Fam%C3%ADlia/field/title/mode/exact/conn/and/maxRecords/100/page/'
a=[]
for p in range(1,8):
 b=cached(u+str(p),'private/mdc_all'+str(p)+'.json',3)
 if not b:break
 try:
  j=json.loads(b);print(j['totalResults'],len(j['items']))
  a.extend(j['items'])
  if p*100>=j['totalResults']:break
 except Exception as e:print(e);break
print(Counter(c['collectionAlias'] for c in a))
for s in a:
 if s['collectionAlias'] in ['afcecag','afceccf','afcecin','bcsalvany','ffmgausachs']:continue
 print(s['collectionAlias'],s['itemId'],s['filetype'],s['title'][:104])
