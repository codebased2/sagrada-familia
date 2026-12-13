from projectset import *
import re
dest=Path('delivery')
def checkcams():
 data=json.load(open(dest/'cameras.json'))
 assert set(x['n'] for x in data)==set(direct|study)
 tri=np.random.default_rng(1960).integers(0,len(v),5000)
 for d in data:
  n=d['n']
  with np.load(dest/f'cameras/{n}.npz',allow_pickle=False) as a:
   assert np.allclose(d['K'],a['K']) and np.allclose(d['R'],a['R'])
   assert abs(np.linalg.det(a['R'])-1.)<1.e-8
   assert np.linalg.norm(a['R']@a['C']+a['t'])<1.e-9
   assert a['face_weight'].shape==(len(f),) and a['vertex_z'].shape==(len(v),)
   assert a['face_visibility'].max()<=7 and a['vertex_weight'].max()<=1.00001
   assert np.all(a['face_weight'][a['face_visibility']==0]==0)
   assert sha(d['path'])==d['source_sha1']
   q=project(v[tri],a['params'],a['w'],a['h'])
   uv=(q[:,:2]+.5)/[a['w'],a['h']];uv[:,1]=1-uv[:,1];uv[q[:,2]<.8]=-1.
   assert np.allclose(uv,a['vertex_uv'][tri],atol=1.e-6)
 print('Cameras and projection verified',len(data))
def checkmats():
 for j in range(8):
  p=dest/f'detail/detail{j:02}.png'
  m=cv2.imread(str(p),cv2.IMREAD_UNCHANGED)
  assert m.shape==(4096,4096) and 18<=m.min()<128<m.max()<=238
  a=cv2.imread(str(dest/f'detail/support{j:02}.png'),0)
  assert a.shape==(1024,1024) and a.max()>230 and a.min()==0
 for file in ['suggestions','side_gables']:
  a=np.load(dest/f'period/{file}.npz')
  for k in a.files:assert a[k].shape==(len(f),) and a[k].dtype==np.bool_ and 800<a[k].sum()<5000
 print('Textures and candidate groups verified')
def checkdocs():
 for p in dest.rglob('*.md'):
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if not link.startswith('http'):assert (p.parent/link).exists(),(p,link)
 for tab in ['sources.csv','archives.csv','detail_sources.csv','upper/sources.csv']:
  a=list(csv.DictReader(open(dest/tab)))
  for row in a:
   p=Path(row['local_file'])
   assert p.is_file() and sha(p)==row['sha1_local']
   assert row.get('source_url',row.get('source_page','')).startswith('http') and row['url_for_local_bytes'].startswith('http'),(tab,p)
  print(tab,len(a),'records and checksums verified')
def manifest():
 rows=[]
 for p in sorted(dest.rglob('*')):
  if p.is_file() and p.name!='sha256.txt' and '__pycache__' not in p.parts:rows.append(f"{sha(p,'sha256')}  {p.relative_to(dest)}")
 (dest/'sha256.txt').write_text('\n'.join(rows)+'\n')
 print('SHA-256 manifest',len(rows))
if __name__=='__main__':
 checkcams();checkmats();checkdocs();manifest()
