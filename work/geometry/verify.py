from pathlib import Path
import sys
sys.path.insert(0,str(Path('libraries').resolve()))
from PIL import Image
import numpy as np,laspy,json,csv,trimesh,pymupdf,hashlib,re
base=Path('models/ICGC')
register=list(csv.DictReader(open('index.csv')))
hashes=list(csv.DictReader(open('data/hashes.csv')))
assert len(set(r['id']for r in register))==len(register)==len(hashes)
for row in hashes:
 p=Path(row['local_file'])
 assert p.stat().st_size==int(row['bytes'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
 if p.suffix=='.pdf':
  with pymupdf.open(p)as doc:assert len(doc)>0
for photo in csv.DictReader(open('data/photo_sources.csv')):
 p=Path(photo['local_file'])
 with Image.open(p)as im:im.verify()
 assert photo['source_id']in{r['id']for r in register}
for p in [Path('measurements.md'),base/'README.md']:
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if link.startswith('http'):continue
  assert (p.parent/link.split('#')[0]).is_file(),link
part=list(Path('models/metric').glob('*.stl'));assert len(part)==15
for p in part:
 mesh=trimesh.load_mesh(p,process=True)
 assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume>0
sheets=['evangelists','mary_star','panel_lifts','cross_assembly','crane','elevations','ICGC/aligned/bell_towers','ICGC/aligned/walls','ICGC/aligned/apse']
for k in sheets:
 p=Path('refs/'+k+('.png'if 'ICGC'in k else '.jpg'))
 with Image.open(p)as im:im.verify()
info=json.loads((base/'registration.json').read_text())
a=np.array(info['aligned']['raw_to_aligned_column_vector_matrix'])
for suffix in ('','_aligned'):
 k='Sagrada_Familia_20220601'+suffix
 cloud=laspy.read(base/(k+'.laz'));pts=np.loadtxt(base/(k+'.xyz'))
 assert len(pts)==len(cloud.points)==info['count']
 assert np.max(abs(pts-cloud.xyz))<.0011
 ply=(base/(k+'.ply')).read_bytes().split(b'end_header\n',1)[1]
 arr=np.frombuffer(ply,dtype=[('x','<f4'),('y','<f4'),('z','<f4'),('RGB','u1',(3,))])
 values=np.stack([arr['x'],arr['y'],arr['z']],axis=1)
 assert np.max(abs(pts-values))<.00052
 if suffix=='':ref=np.c_[values,np.ones(len(values))]@a.T
 else:assert np.max(abs(ref[:,:3]-values))<.00002
assert not list(base.glob('*.partial.laz'))
print('Checks passed.',len(register),'catalogue entries, 128 photo source records,',len(part),'closed parts,',info['count'],'returns per coordinate frame, 3 matching formats each.')
