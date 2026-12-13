from fetch import *
a=json.load(open('private/upc'))['_embedded']['searchResult']
upc=[]
for i,ob in enumerate(a['_embedded']['objects']):
 b=ob['_embedded']['indexableObject']; md={k[3:]:', '.join(i['value'] for i in v) for k,v in b['metadata'].items()}
 r=dict(id=md['identifier.inventorynumber'],year=md['date.issued'],title=md['title'],author=md.get('contributor.author','Unidentified')+' / Arxiu EtsaB · Càtedra Gaudí, UPC. Fons Manuel de Dalmases i de Riba',source_url=md['identifier.uri'],license=md.get('rights','unknown')+' · '+md.get('rights.access',''),local_file='',notes=md.get('description.abstract',''))
 print(r['id'],r['year'],r['notes'][:120],flush=True)
 upc.append(r)
Path('private/upc_ord.json').write_text(json.dumps(upc,ensure_ascii=False,indent=1))
for c in ['Plans of the Sagrada Família','Construction of the Sagrada Família','Historical images of the Sagrada Família','Exterior of the Sagrada Família','Interiors of the Sagrada Família']:
 try:
  sub=cat(c,'subcat');print(c,[a['title'] for a in sub],flush=True)
  items=cat(c);print(c,len(items),flush=True)
  for a in items:
   if 'imageinfo' not in a: continue
   s=meta(a)
   print(s['id'],s.get('DateTimeOriginal','?')[:10],s['filename'][:64],s['size'],flush=True)
 except Exception as e:print(e,flush=True)
