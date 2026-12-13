from fetch import *
base='https://mdc.csuc.cat'
def look(url,save):
 try:
  if not Path('private/'+save).exists():
   r=requests.get(url,headers=HEAD,timeout=25)
   print(url,r.status_code,len(r.content),r.headers.get('Content-type'),r.content[:90],flush=True)
   if r.status_code==200:Path('private/'+save).write_bytes(r.content)
 except Exception as e:print(e)
if __name__=='__main__':
 for url,save in [('/digital/api/singleitem/collection/afcecag/id/46694','mdc_meta'),('/iiif/2/afcecag:46694/info.json','mdc_info'),('/iiif/2/afcecag:46694/manifest.json','mdc_manifest'),('/digital/api/search/collection/afcecag/searchterm/Sagrada%20Fam%C3%ADlia/field/title/mode/exact/conn/and/maxRecords/100','mdc_search'),('/digital/api/singleitem/collection/afceccf/id/35055','mdc_meta2')]:
  look(base+url,save)
  time.sleep(1)
