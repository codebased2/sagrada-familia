from pathlib import Path
import json,requests,time,html,bs4,io
from PIL import Image
from urllib.parse import unquote
ua={'User-Agent':'ArchitecturalReference/1.0 (Sagrada Familia 3D visual study for a local film, Commons media and rights metadata)'}
url='https://commons.wikimedia.org/w/api.php'
s=requests.Session();s.headers.update(ua)
def req(**q):
 params={'action':'query','format':'json','formatversion':2}
 params.update(q)
 r=s.get(url,params=params,timeout=24);r.raise_for_status()
 return r.json()
def fetch(key,q,kind='cat'):
 op=Path('data/commons/'+key+'.json')
 if op.exists():return json.load(open(op))
 if kind=='cat':args={'generator':'categorymembers','gcmtitle':'Category:'+q,'gcmtype':'file|subcat','gcmlimit':45}
 else:args={'generator':'search','gsrsearch':q,'gsrnamespace':6,'gsrlimit':35}
 result=req(**args,prop='imageinfo',iiprop='url|size|extmetadata|sha1',iiurlwidth=520,iiextmetadatafilter='LicenseShortName|Artist|ImageDescription|DateTimeOriginal|LicenseUrl|Credit|Attribution')
 if result.get('error'):print(key,result['error']);return []
 pages=result.get('query',{}).get('pages',[])
 op.write_text(json.dumps(pages,ensure_ascii=False,indent=1));return pages
cats={k:'Tower of Saint '+k+' in the Sagrada Família' for k in ('Matthew','Mark','Luke','John')}
cats.update({'Evangelists':'Four evangelists towers of the Sagrada Família','Sculptures':'Sculptures of Four Evangelists in the Sagrada Família','Jesus':'Tower of Jesus Christ of the Sagrada Família','Mary':'Tower of the Virgin Mary in the Sagrada Família'})
keywords={'Eagle':'"Sagrada Família" "eagle" Barcelona filetype:bitmap', 'Angel':'"Sagrada Família" "Matthew" "tower" Barcelona filetype:bitmap','Tetra':'"Sagrada Família" "Tetramorf" Barcelona filetype:bitmap','JesusTorre':'"Sagrada Família" "Torre de Jesucrist" 2026 filetype:bitmap', 'Christ':'"Sagrada Família" "Tower of Jesus Christ" 2025 filetype:bitmap'}
if __name__=='__main__':
 for key,query in [*cats.items(),*keywords.items()]:
  try:
   rows=fetch(key,query,'cat'if key in cats else 'search')
   print(key,len(rows),[r['title'] for r in rows if r['ns']==14][:8],[r['title'] for r in rows if r['ns']==6][:2])
   time.sleep(.4)
  except Exception as ex:print(key,str(ex)[:240])
