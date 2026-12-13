from pathlib import Path
from urllib.parse import quote
import requests,json,sys
urlbase="https://cartotecadigital.icgc.cat"
def get(url,file):
 f=Path(file)
 if not f.is_file():
  r=requests.get(url,headers={'User-Agent':'Casa-de-Llum/1.0 independent Barcelona urban history study'},timeout=24)
  if r.status_code!=200:
   print(r.status_code,r.reason,url,r.content[:160]);return b''
  f.write_bytes(r.content)
 return f.read_bytes()
def search(coll,term,field='all'):
 url=f'{urlbase}/digital/api/search/collection/{coll}/searchterm/{quote(term)}/field/{field}/mode/exact/conn/and/maxRecords/100'
 d=get(url,'records/'+coll+'-'+term+'.json')
 if not d:return
 res=json.loads(d);print(res.get('totalResults'),term)
 for r in res['items'][:28]:print(r['itemId'],r['title'],', '.join(a['value'][:50] for a in r['metadataFields'])[:160])
def item(coll,id):
 url=f'{urlbase}/digital/api/singleitem/collection/{coll}/id/{id}'
 info=json.loads(get(url,'records/'+coll+'-'+str(id)+'.json'))
 print(info.get('imageUri'),[(v['label'],v['value'])for v in info['fields'] if v.get('value')])
 return info
if __name__=='__main__':
 if sys.argv[1]=='item':item(*sys.argv[2:])
 else:search(*sys.argv[1:])
