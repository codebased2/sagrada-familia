from mdc_collect import *
base='https://cartotecadigital.icgc.cat'
def row(id):
 p='private/icgc'+str(id)+'.json'
 url=base+'/digital/api/singleitem/collection/catalunya/id/'+str(id)
 d=cached(url,p)
 if d:
  md=json.loads(d)
  print({k:md[k] if k!='objectInfo' else str(md[k])[:250] for k in ('filename','imageUri','downloadUri','objectInfo')})
  print([(k['label'], k['value'][:134]) for k in md['fields'] if k.get('value')])
  return md
def search(term):
 u=base+'/digital/api/search/collection/catalunya/searchterm/'+urllib.parse.quote(term)+'/field/title/mode/exact/conn/and/maxRecords/100'
 d=cached(u,'private/icgcs_'+term+'.json')
 if not d:return []
 s=json.loads(d);print(s['totalResults'])
 for rec in s['items']:print(rec['itemId'],' / '.join(m['value'][:76] for m in rec['metadataFields'])[:190])
 return s['items']
if __name__=='__main__':row(2347);row(1659);search('plano de Barcelona')
