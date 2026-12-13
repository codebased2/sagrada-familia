from pathlib import Path
import requests, io, csv,zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
P=Path('city')
A='https://www.catastro.hacienda.gob.es/INSPIRE/Buildings/08/08900-BARCELONA/A.ES.SDGC.BU.08900.zip'
B='https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms'
origin=(430987,4583894)
def save(url,name,params={}):
    path=P/name
    if path.is_file(): return
    print('Request',name,flush=True)
    r=requests.get(url,params=params,timeout=170)
    r.raise_for_status()
    if name.endswith('jpg'):
        im=Image.open(io.BytesIO(r.content))
        if im.getextrema()[0][0]==im.getextrema()[0][1]:
            print('empty',name);return
        sm=im.copy();sm.thumbnail((800,800));sm.save(P/('check_'+name),quality=88)
    else:
        f=zipfile.ZipFile(io.BytesIO(r.content))
        print([(i.filename,i.file_size) for i in f.infolist()][:20])
    path.write_bytes(r.content)
    with open(P/'sources.tsv','a') as t:print(name,r.url,sep='\t',file=t)
    print(name,len(r.content),flush=True)
def submit(a):
    try:
        if a=='cat':return save(A,'bcn.zip')
        layer,num,sz=a
        x,y=origin
        box=','.join(map(str,(x-num,y-num,x+num,y+num)))
        save(B,f"{layer}_{num}.jpg",dict(SERVICE='WMS',VERSION='1.3.0',REQUEST='GetMap',LAYERS='ortofoto_'+layer,CRS='EPSG:25831',BBOX=box,WIDTH=sz,HEIGHT=sz,STYLES='',FORMAT='image/jpeg'))
    except Exception as e:print(a,e,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:
    list(pool.map(submit,['cat',('color_2025',512,4096),('color_2025',2400,4096),('color_2025',175,1400),('10cm_color_2020',200,4000),('color_2010',400,2400),('color_2000',400,1800),('blanc_i_negre_1994-1997',400,1600),('blanc_i_negre_1983-1989',400,1600),('blanc_i_negre_1970-1977',400,1600),('blanc_i_negre_1956-1957',800,2400),('blanc_i_negre_1945-1946',800,1600)]))
