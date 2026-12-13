import numpy as np,trimesh as tm
from pathlib import Path
from PIL import Image
import csv,json
P=Path('cast');F=P/'mesh';F.mkdir(exist_ok=True)
rows=[]
for p in sorted(P.glob('*.glb')):
 name=p.stem; npfile=F/(name+'.npz');imfile=F/(name+'.jpg')
 if not npfile.exists():
  try:
   m=tm.load(p,force='mesh',process=False);v=np.array(m.vertices[:,[0,2,1]],dtype=np.float32)
   v[:,1]*=-1
   v[:,:2]-=(v[:,:2].min(axis=0)+v[:,:2].max(axis=0))/2;v[:,2]-=v[:,2].min()
   t=m.visual.material.baseColorTexture.convert('RGB')
   mx=1536 if (any(k in name for k in ['worker','carpenter','horse','waistcoat','rope','farmer','tailor'])) else 1024
   t.thumbnail((mx,mx),Image.Resampling.LANCZOS);t.save(imfile,quality=95,subsampling=0)
   np.savez_compressed(npfile,v=v.astype('f'),f=np.array(m.faces,dtype='i'),uv=np.array(m.visual.uv,dtype='f'))
   print(name,np.round(np.ptp(v,axis=0),2))
  except Exception as ex:print('ERROR',name,ex);continue
 rows.append([name,'',name.replace('-',' ').title(),'Mint','https://mint.gg/free-3d-models/'+name,'CC0 1.0',p.name,'Source asset. Poses, materials, props and movements are reconstructed.'])
with (P/'index.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','year','title','author','source_url','license','local_file','notes']);w.writerows(rows)

