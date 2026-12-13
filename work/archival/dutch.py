from acquire import *
from mdc_collect import cached
ids='W68075684 W65202795 W65202804 W65202810 W65202819 W65202827'.split()
def run():
 items=combine(); rows=[]
 for key in ids:
  ref=items[key]['Credit'].split('/')[-1]
  url='https://www.nationaalarchief.nl/onderzoeken/fotocollectie/'+ref
  dat=cached(url,'private/'+key+'.html',2.5)
  if not dat:continue
  s=dat.decode('utf-8').replace('\\u0022','"').replace('\\','')
  r=re.search('"downloadURI":"(https://service.archief.nl/gaf/api/file/v1/original/[a-z0-9-]+)"',s)
  if not r or 'Nationaal Archief, CC0' not in s:print('Missing permission or public link',key);continue
  fn='files/'+key+'.jpg'
  data=cached(r[1],fn,3)
  if not data:continue
  try:
   with Image.open(BytesIO(data)) as jj:print(key,len(data),jj.size,items[key]['size'],flush=True);jj.verify()
   rows.append(dict(id=key,title=Path(items[key]['filename']).stem,year='1957',author='Harry Pot / Anefo · Nationaal Archief, The Hague · 2.24.01.03',source_url=url,license='CC0 1.0',local_file=fn,notes='Anefo negative from the 27 January 1957 Barcelona assignment.'))
   Path('private/dutch_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
  except Exception as e:print(e)
if __name__=='__main__':run()
