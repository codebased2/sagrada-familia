from fetch import *
from mdc_collect import cached
from io import BytesIO
from PIL import ImageStat
wms='https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms'
def params(name,d=768,n=1536):
 e=430987;m=4583894
 bbox=','.join(str(v) for v in [e-d/2,m-d/2,e+d/2,m+d/2])
 return dict(SERVICE='WMS',VERSION='1.3.0',REQUEST='GetMap',LAYERS=name,CRS='EPSG:25831',BBOX=bbox,WIDTH=n,HEIGHT=n,STYLES='',FORMAT='image/jpeg')
def run():
 r=[]
 for yr in ('1945-1946','1956-1957','1970-1977','1983-1989','1990','1993','1994-1997','2000-2003','2004-2005','2006-2007','2008','2009','2010','2016','2020','2021','2022','2023','2024','2025'):
  name=('ortofoto_blanc_i_negre_' if yr in ('1945-1946','1956-1957','1970-1977','1983-1989','1990','1994-1997') else 'ortofoto_color_')+yr
  d=768;n=1536 if int(yr[:4])<2000 else 3072
  pr=params(name,d,n);url=wms+'?'+urllib.parse.urlencode(pr,safe=',:/')
  fid='ICGC'+yr;path='files/'+fid+'.jpg'; data=cached(url,path,2)
  if not data:continue
  try:
   with Image.open(BytesIO(data)) as img:
    std=ImageStat.Stat(img).stddev
    print(fid,img.size,len(data),std,flush=True)
    if max(std)<6:continue
   fi=dict(**pr)
   fi.update(REQUEST='GetFeatureInfo',QUERY_LAYERS=name,I=n//2,J=n//2,INFO_FORMAT='application/json')
   fdata=cached(wms+'?'+urllib.parse.urlencode(fi,safe=',:/'),'private/'+fid+'.json',1)
   if fdata:print(fdata[:460],flush=True)
   r.append(dict(id=fid,year=yr,title='Sagrada Família and the Eixample · 768 m orthophoto',author='Institut Cartogràfic i Geològic de Catalunya (ICGC)',source_url=url,license='CC BY 4.0',local_file=path,notes='Layer '+name+'. North at top. EPSG 25831. Dates are the layer flight window. Structures above terrain may lean away from their ground position.'))
   Path('private/ortho_catalog.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
  except Exception as e:
   print('failure',e, data[:260],flush=True);Path(path).rename('private/'+fid+'.error')
if __name__=='__main__':run()
