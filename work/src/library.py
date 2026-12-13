import requests,os,io,hashlib,time,pathlib,math,re,json
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
from pathlib import Path
from PIL import Image
import numpy as np, cv2
from pyproj import Transformer
def download(url,path,sig=None):
 if path.is_file():return
 for t in range(3):
  try:
   r=requests.get(url,timeout=65);r.raise_for_status()
   if sig is not None:
    digest=hashlib.sha1(b'blob '+str(len(r.content)).encode()+b'\x00'+r.content).hexdigest()
    if sig!=digest:raise ValueError('Mismatched source digest')
   path.write_bytes(r.content);return
  except Exception as e:print('FETCH',e,url[:96],flush=True);time.sleep(1+t)
def geo():
 p=Path('city');tile=p/'heights';tile.mkdir(exist_ok=True)
 z=11;x0=2.1743496;y0=41.4035891;sz=2**z
 def coords(x,y):
  return (x/360+.5)*sz,(1.-np.arcsinh(np.tan(np.radians(y)))/np.pi)*.5*sz
 cx,cy=coords(x0,y0);i=int(cx)-1;j=int(cy)-1
 grid=np.zeros((3*256,3*256),float)
 for x in range(i,i+3):
  for y in range(j,j+3):
   url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
   path=tile/f'{x}_{y}.png';download(url,path)
   arr=np.asarray(Image.open(path),dtype=float)
   grid[(y-j)*256:(y+1-j)*256,(x-i)*256:(x+1-i)*256]=arr[:,:,0]*256+arr[:,:,1]+arr[:,:,2]/256.-32768
 mat=json.loads((p/'parts.json').read_text());basis=np.array(mat['basis']);origin=np.array(mat['origin'])
 ct=Transformer.from_crs(25831,4326,always_xy=True)
 xy=np.stack(np.meshgrid(np.arange(-12000,12001,20.),np.arange(-12000,12001,20.)),axis=-1)@basis.T+origin
 u,v=coords(*ct.transform(xy[:,:,0],xy[:,:,1]))
 top=cv2.remap(grid.astype('f'),np.float32((u-i)*256-.5),np.float32((v-j)*256-.5),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
 top=cv2.GaussianBlur(top,(7,7),1.3)
 h=top[600,600]
 print('Terrarium',h,top.min(),top.max(),flush=True)
 np.save(p/'dtm.npy',top-h)
 download('https://raw.githubusercontent.com/tilezen/joerd/master/docs/attribution.md',p/'terrain.txt')
 url='https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=ortofoto_color_2025&CRS=EPSG:25831&BBOX=418987,4571894,442987,4595894&WIDTH=4096&HEIGHT=4096&STYLES=&FORMAT=image/jpeg'
 download(url,p/'color_2025_12000.jpg')
 im=Image.open(p/'color_2025_12000.jpg');im.thumbnail((780,780));im.save('qa/horizon.jpg')
 with open(p/'sources.tsv','a') as f:print('color_2025_12000.jpg',url,sep='\t',file=f)
def sounds():
 root=Path('audio/orchestra');root.mkdir(exist_ok=True)
 d=json.load(open('audio/lib.json'));targets=[];table={}
 for item in d['tree']:
  k=item['path']
  if not k.lower().endswith('.wav'):continue
  name=k.split('/')[-1]; folder=k.split('/')[1]
  if any([('Strings/' in k and 'Section' in k and 'susvib' in k.lower() and ('_v1' in name or ('Violin' in k and 'v2' in name))),
   ('Strings/Solo Contrabass/SusNV' in k and 'v1' in name),('Strings/Harp' in k and not ('7_' in name or '6_' in name)),('Keys/Upright Piano/Player_dyn1' in k and 8<=int(name[-7:-4])<=39),
   ('Cello Section/spic' in k and 'v1' in name and 'rr1' in name.lower()),
   ('Keys/Organ/Quiet/' in k and int(re.findall(r'_(\d+)',name)[0])%6==0 if re.findall(r'_(\d+)',name) else False),
   ('Percussion/' in k and any(what in name for what in ['TB_hit','susCymb1-cresc-','Ratchet1-Crank','Ratchet1-Slow','Anvil_Hit1_v1','BrakeDrum1_Hammer_v1','BDrumNewhit_v2_rr1','gongHit_p','Claves1_Hit_v1_rr1']))]):
   f=root/(folder.replace(' ','_')+'__'+name); url='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/'+d['sha']+'/'+quote(k,safe='/')
   targets.append((url,f,item['sha']));table[f.name]=k
 print('Orchestra',len(table),round(sum(item['size'] for item in d['tree'] if item['path'] in table.values())/1e6,2),'MB',flush=True)
 with ThreadPoolExecutor(3) as pool:list(pool.map(lambda t:download(*t),targets))
 Path('audio/orchestra.json').write_text(json.dumps(table,indent=2))
 print('Assets',len(list(root.glob('*.wav'))))
with ThreadPoolExecutor(2) as pool:list(pool.map(lambda f:f(),[geo,sounds]))

