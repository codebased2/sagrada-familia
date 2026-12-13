"""ICGC Cat3 airborne LiDAR. Fetch one tile at a time and retain only the Sagrada Família block."""
from pathlib import Path
import sys,json,requests,time,hashlib,os
sys.path.insert(0,str(Path('libraries').resolve()))
import numpy as np,laspy,pyproj
meta=json.load(open('data/lidar_urls.json'))
root=Path('models/ICGC');root.mkdir(exist_ok=True)
transformer=pyproj.Transformer.from_crs(4326,25831,always_xy=True)
lon,lat=2.1743496,41.4035891
e0,n0=transformer.transform(lon,lat)
lon1,lat1,_=pyproj.Geod(ellps='WGS84').fwd(lon,lat,44,100)
e1,n1=transformer.transform(lon1,lat1)
cosX,sinX=(e1-e0)/100.,(n1-n0)/100.
def local(east,north):
 return ((east-e0)*cosX+(north-n0)*sinX)/(cosX**2+sinX**2), (-(east-e0)*sinX+(north-n0)*cosX)/(cosX**2+sinX**2)
def fetch(v):
 k=v['id']; url=v['url'];size=v['size']
 mini=root/(k+'.npz')
 if mini.exists():print('cached',k,flush=True);return
 path=root/(k+'.partial.laz')
 if not path.exists() or path.stat().st_size!=size:
  for attempt in range(3):
   begin=path.stat().st_size if path.exists()else 0
   try:
    with requests.get(url,stream=True,timeout=(15,35),headers={'Range':f'bytes={begin}-{size-1}'})as r:
     print('fetch',k,r.status_code,begin,r.headers.get('content-length'),flush=True)
     r.raise_for_status()
     if r.status_code==200:begin=0
     if r.status_code==206:assert r.headers.get('Content-Range')==f'bytes {begin}-{size-1}/{size}'
     with path.open('ab'if begin else 'wb') as fp:
      for i,block in enumerate(r.iter_content(1024*1024)):
       fp.write(block)
       if i%80==0:print(k,fp.tell(),flush=True)
    if path.stat().st_size==size:break
   except (AssertionError,requests.RequestException)as exc:
    print('retry',k,type(exc),str(exc)[:110],flush=True);time.sleep(2)
 assert path.stat().st_size==size
 with open(path,'rb')as handle:v['source_sha256']=hashlib.file_digest(handle,'sha256').hexdigest()
 slots=[]
 with laspy.open(path,read_evlrs=False)as cloud:
  h=cloud.header
  print(k,h.point_count,h.creation_date,h.point_format,h.generating_software,flush=True)
  v.update(full_tile_points=h.point_count,creation_date=str(h.creation_date),global_encoding=h.global_encoding.value,point_format=str(h.point_format),coord_reference=str(h.parse_crs()))
  for sample in cloud.chunk_iterator(160000):
   X=np.asarray(sample.x);Y=np.asarray(sample.y)
   a=(abs(X-e0)<96)&(abs(Y-n0)<96)
   if not np.any(a):continue
   x,y=local(X[a],Y[a]);p=sample[a]
   inside=(abs(x)<66)&(abs(y)<66)
   if not np.any(inside):continue
   slots.append(dict(x=x[inside].astype('f4'),y=y[inside].astype('f4'),z=np.asarray(p.z)[inside].astype('f4'),gps=np.asarray(p.gps_time)[inside],classification=np.asarray(p.classification)[inside],returns=np.asarray(p.return_number)[inside],intensity=np.asarray(p.intensity)[inside],color=np.column_stack((p.red,p.green,p.blue))[inside,:]))
 b={key:np.concatenate([s[key]for s in slots])for key in slots[0]}
 np.savez_compressed(mini,**b)
 with np.load(mini) as data:
  assert np.array_equal(data['x'],b['x']) and np.array_equal(data['color'],b['color'])
 v.update(block_points=len(b['x']),block_x=[float(b['x'].min()),float(b['x'].max())],block_y=[float(b['y'].min()),float(b['y'].max())],block_z=[float(b['z'].min()),float(b['z'].max())])
 print(k,len(b['x']),b['gps'].min(),b['gps'].max(),np.unique(b['classification'],return_counts=True),np.percentile(b['color'],[5,75,99]),np.percentile(b['z'],[0,5,25,65,90,99,100]),flush=True)
 (root/(k+'.json')).write_text(json.dumps(v,indent=2))
 path.unlink()
for v in meta:fetch(v)
