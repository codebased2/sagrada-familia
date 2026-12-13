from fetch import *
def run():
 items=[]
 for yr in (1970,1972,1980,1991,1992,1998,1999,1965,1983,1988,1950,1957):
  name=f'Construction of the Sagrada Família in {yr}'
  try:
   time.sleep(4); cats=cat(name,'subcat')
   print(yr,[a['title'] for a in cats],flush=True)
   for sc in cats:
    cl=sc['title'][9:];time.sleep(4)
    for ob in cat(cl):
     if 'imageinfo' not in ob:continue
     m=meta(ob);print(m['id'],m.get('DateTimeOriginal','?')[:18],m['filename'][:60],m.get('LicenseShortName','?'),m['size'],flush=True)
     items.append({'catalog':name,**m})
    Path('private/months.json').write_text(json.dumps(items,ensure_ascii=False,indent=1))
  except Exception as e:print('failure',yr,e,flush=True)
if __name__=='__main__':run()
