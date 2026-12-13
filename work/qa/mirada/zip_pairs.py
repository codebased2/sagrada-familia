import hashlib,json,csv,io,zipfile,os
from pathlib import Path
from PIL import Image
root=Path('../outputs/Stills')
shots=json.loads(Path('qa/mirada/all-pairs.json').read_text())
target=root/'Sagrada Familia - All 12 pairs.zip'
base='Sagrada Familia - 12 pairs/'
metadata=io.StringIO()
table=csv.writer(metadata)
table.writerow(['Pair','Title','Era in film','Timecode (24 fps)','Scene','Camera','Scene frame','Edit frame','Triangles in viewport'])
files={}
for x in shots:
 table.writerow([x['idx'],x['title'],x['year'],x['time'],x['scene']+'.blend',x['camera'],x['frame'],x['edit'],x['tris']])
 for k,folder,orig,sz,sub in [('a','07 Pairs','final',(3840,2160),'01 Originals'),('b','07 Pairs','blender',(5120,2764),'01 Originals'),('t','08 Paired images',None,(3200,3536),'02 Combined')]:
  p=root/folder/x[k]
  with Image.open(p) as photo:
   assert photo.size==sz and photo.format=='JPEG'
   photo.load()
  assert not orig or p.read_bytes()==(root/x[orig]).read_bytes()
  files[p]=sub+'/'+x[k]
for p in ['All 12 pairs.jpg','Film credits.html']:files[root/p]=p
tmp=target.with_suffix('.part')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_STORED) as z:
 for p,f in files.items():z.write(p,base+f)
 z.writestr(base+'Camera index.csv','\ufeff'+metadata.getvalue())
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 assert len(z.namelist())==39
 for p,f in files.items():assert z.read(base+f)==p.read_bytes()
 print('Verified',len(shots),'pairs',len(z.namelist()),'members',tmp.stat().st_size,'bytes')
os.replace(tmp,target)
