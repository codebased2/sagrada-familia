from fetch import *
def query():
 items={}
 for cl in ['Plans of the Sagrada Família','Plan views by Antoni Gaudí of the Sagrada Família']+[f'Construction of the Sagrada Família in the {yr}s' for yr in (1950,1960,1970,1980,1990,2000,1880,1890,1900,1910,1920,1930)]+['Historical images of Portal of Rosary of the Sagrada Família','Historical images of School building at the Sagrada Família']:
  for kind in ('file','subcat'):
   try:
    time.sleep(3)
    rs=cat(cl,kind)
    if kind=='subcat':
     print('===',cl,len(rs),[s['title'] for s in rs][:18],flush=True)
     if cl.endswith('2000s'):
      for sub in rs:
       time.sleep(3)
       for ob in cat(sub['title'][9:]):
        if 'imageinfo' in ob:items[ob['pageid']]={'catalog':sub['title'][9:],**meta(ob)}
    else:
     print('===',cl,len(rs),flush=True)
     for ob in rs:
      if 'imageinfo' in ob:
       m=meta(ob);items[ob['pageid']]={'catalog':cl,**m};print(m['id'],m.get('DateTimeOriginal','?')[:18],m['filename'][:60],m.get('LicenseShortName','?'),m['size'],flush=True)
    Path('private/decades.json').write_text(json.dumps(list(items.values()),ensure_ascii=False,indent=1))
   except Exception as e:print('failure',cl,e,flush=True)
if __name__=='__main__':query()
