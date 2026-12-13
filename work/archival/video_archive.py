from mdc_collect import *
base='https://archive.org/advancedsearch.php'
for j,q in enumerate(['"Sagrada Familia" AND mediatype:movies AND (Barcelona OR Gaudi)','Barcelona AND mediatype:movies AND (collection:prelinger OR collection:homemovies OR collection:ephemera OR collection:opensource_movies) AND year:[1910 TO 1999]']):
 url=base+'?'+urllib.parse.urlencode(dict(q=q,rows=250,output='json',**{'fl[]':['identifier','title','licenseurl','year','creator','description']}),doseq=True)
 data=cached(url,'private/ia'+str(j)+'.json')
 if data:
  obj=json.loads(data)['response'];print('results',obj['numFound'],flush=True)
  for m in obj['docs']:
   s=''.join(str(m.get(i)) for i in ('title','description','identifier'))
   if j==1 and not re.search('gaud[ií]|sagrada|home mov|travelog|home_mov|home-mov|amateur|16mm|8mm|España|travel',s,re.I):continue
   print(m['identifier'][:50],str(m.get('year',''))[:10],str(m.get('title',''))[:68],str(m.get('licenseurl',''))[:90],flush=True)
