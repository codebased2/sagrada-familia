from fetch import *
def run():
 items=[]
 for yr in (1965,1970,1972,1980,1983,1988,1991,1992,1998,1999,1950,1957,1883,1884,1885,1886,1889,1890,1892,1893,1896,1897,1900,1905,1906,1908,1913,1917,1918,1920,1926,1928,1929,1930):
  try:
   cats=f'Construction of the Sagrada Família in {yr}'
   path=Path('private/'+cats+'_file.json')
   if not path.exists():time.sleep(5)
   obs=cat(cats)
   print(yr,len(obs),flush=True)
   for ob in obs:
    if 'imageinfo' not in ob:continue
    m=meta(ob);print(m['id'],m.get('DateTimeOriginal','?')[:18],m['filename'][:60],m.get('LicenseShortName','?'),m['size'],flush=True)
    items.append({'catalog':cats,**m})
   Path('private/years.json').write_text(json.dumps(items,ensure_ascii=False,indent=1))
  except Exception as e:print('failure',yr,e,flush=True)
if __name__=='__main__':run()
