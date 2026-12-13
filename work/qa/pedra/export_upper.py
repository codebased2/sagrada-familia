"""Collect ray correspondences in church metres, per-lens checks and independent side validation.
Only the supplemental directory is written. Requires precomputed dense matching caches.
"""
from upper_controls import *
import export_lenses
from catalog import source_record,writecsv
from additional import specupper
dest=Path('delivery/upper')
side='72748304'
order=[GPUSED,*inputs,side]

def glare(U,V):
 # W727, strong sun flare across Faith at the right edge. Input units from top left.
 r=np.sqrt(((U-.84)/.165)**2+((V-.325)/.128)**2)
 return np.clip((r-1.)/.37,0.,1.)

def masked_setup(s,sc=.5,limit=3570):
 w,h,q,m=setup(s,sc,limit)
 if s['n']==side:
  xs=(np.arange(w,dtype='f')[None,:]+.5)/w
  ys=(np.arange(h,dtype='f')[:,None]+.5)/h
  m=np.minimum(m,np.rint(255.*glare(xs,ys)).astype('B'))
 return w,h,q,m

def records():
 dest.mkdir(exist_ok=True);(dest/'cameras').mkdir(exist_ok=True)
 rows=[];cameras=[]
 export_lenses.dest=dest
 export_lenses.setup=masked_setup
 export_lenses.fitfile=lambda n: T/f'{n}-ties.npz'
 full={x['n']:x for x in json.load(open('delivery/cameras.json'))}
 for n in order:
  s=specupper(n)
  if n==side:
   s['description']='Withheld right view. Bright sun and flare on Faith masked for weights. Diagnostic only.'
   s.update(export_lenses.validate(s))
   export_lenses.pack(s,*geom())
   record={k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in s.items()}
  else:record=full[n]
  camera_path=('' if n==side else '../')+f'cameras/{n}.npz'
  record.update(camera_path=camera_path)
  cameras.append(record)
  row=source_record(Path(s['path']))
  assert row['kind']!='Unverified local copy' and row['sha1_local']==record['source_sha1']
  assert row['url_for_local_bytes'] and row['license_url']
  row.update(use='Withheld side check only' if n==side else 'Reference ray' if n==GPUSED else 'Stereo partner',lens=n,order=order.index(n))
  if n==side:row.update(notes=s['description'])
  rows.append(row)
 (dest/'cameras.json').write_text(json.dumps(cameras,indent=2,ensure_ascii=False)+'\n')
 writecsv(dest/'sources.csv',rows)

def scores(x,labels):
 if not len(x): return {f'{labels}_{lab}':'' for lab in ['p10','median','p90']}
 return {f'{labels}_{lab}':round(float(t),5) for lab,t in zip(['p10','median','p90'],np.percentile(x,[10,50,90]))}

def package():
 P,sel,k,weights,resids,gain,drift,same,n,q,local=dataset()
 # Keep matching samples from the lower mesh to judge bias in the same coordinate frame.
 sel&=P[:,2]<=50.
 P=P[sel];x,y,z=P.T
 weights=weights[sel];resids=resids[sel];gain=gain[sel]
 n=n[sel];q=q[sel];local=local[sel];drift=drift[sel];same=same[sel]
 rc=np.column_stack(np.where(k))[sel]
 uvs=[];depths=[];accept=[]
 for name in order:
  s=specupper(name);proj=project(P,s['params'],s['w'],s['h'])
  S=(proj[:,:2]+.5)/[s['w'],s['h']]
  ok=(S[:,0]>.007)&(S[:,0]<.993)&(S[:,1]>.007)&(S[:,1]<.993)&(proj[:,2]>.8)
  v0=ok.astype('f')
  if name==side:v0*=glare(S[:,0],S[:,1])
  accept.append(v0)
  S[:,1]=1.-S[:,1]
  uvs.append(S.astype('f'));depths.append(proj[:,2].astype('f'))
 inside=np.stack(accept,axis=-1);uvs=np.stack(uvs,axis=1);depths=np.stack(depths,axis=1)
 side_raw=(weights[:,-1]>.16)&(np.abs(resids[:,-1])<.25)
 checked=side_raw&(inside[:,-1]>.995)
 gain0=np.clip(q/3.5,0.,1.)*np.sqrt(local)
 gainall=np.column_stack([gain0,gain])*inside
 # Exclude obvious frame-edge matches and glare from the stricter check.
 trustworthy=checked&(np.sum(gainall[:,1:-1]>.10,axis=1)>=3)&(gainall[:,0]>.16)&(same<.08)
 tower,rerr,offset=sections(P)
 lo=(z<37.5)&np.isfinite(drift)
 hi=(z>=38.)&(z<=50.)
 result=dict(lenses=np.asarray(order),xyz=P.astype('f'),z_cam=depths,
  uv=uvs,match_weight=gainall.astype('f'),valid=inside.astype('f'),
  raw_score=weights.astype('f'),ray_dx_m=resids.astype('f'),
  votes=n.astype('B'),peak=q.astype('f'),nearby=local.astype('f'),
  repeat_dx_m=same.astype('f'),mesh_depth_delta_m=np.where(lo,drift,np.nan).astype('f'),
  row_col=rc.astype('i'),upper=hi,side_ray=side_raw,side_clear=checked,
  strict=trustworthy,tower=tower.astype('B'),offset_y_scaled=offset.astype('f'),section_delta_m=rerr.astype('f'))
 np.savez_compressed(dest/'controls.npz',**result)
 rows=[]
 labels=['Barnabas','Simon','Jude','Matthias']
 for label,mask in [('all',np.ones(len(P),bool)),('side_ray',side_raw),('side_clear',checked),('strict',trustworthy)]:
  for band,bm in [('lower',lo),('upper',hi),('38–41',hi&(z<41)),('41–44',hi&(z>=41)&(z<44)),('44–47',hi&(z>=44)&(z<47)),('47–50',hi&(z>=47))]:
   ii=mask&bm
   region=ii&(offset<.7)&(x>=34.5)
   rows.append(dict(selection=label,band=band,count=ii.sum(),**scores(abs(drift[ii]) if band=='lower' else [],'mesh_abs_m'),**scores(abs(resids[ii&side_raw,-1]),'matched_side_abs_m'),shell_count=region.sum(),**scores(rerr[region],'section_delta_m'),**{b:int(np.sum(region&(tower==i))) for i,b in enumerate(labels)}))
   if band in ['lower','upper']:print(label,band,rows[-1],flush=True)
 writecsv(dest/'support.csv',rows)
 lensrows=[]
 for j,name in enumerate(order):
  for label,mask in [('lower',lo),('upper',hi),('upper_strict',hi&trustworthy)]:
   ok=mask&(gainall[:,j]>.10)
   lensrows.append(dict(lens=name,band=label,count=mask.sum(),in_frame_and_clear=np.sum(mask&(inside[:,j]>.995)),score_gt_010=ok.sum(),**scores(abs(resids[ok,j-1]) if j else [],'vote_abs_m')))
 writecsv(dest/'by_lens.csv',lensrows)
 print('Packaged',len(P),len(order),flush=True)

def check():
 d=np.load(dest/'controls.npz',allow_pickle=False)
 p=d['xyz'];n=len(p)
 assert d['uv'].shape==(n,len(order),2)
 assert np.all(np.isfinite(p)) and np.all((p[:,2]>=31.75)&(p[:,2]<=50.))
 assert np.all((d['votes']>=3)&(d['votes']<=5)) and np.all(d['repeat_dx_m']<.108)
 assert d['strict'].sum()>2000 and np.all(d['side_clear'][d['strict']])
 assert np.all(d['match_weight']>=0.) and np.all(d['match_weight']<=1.)
 assert np.all(d['match_weight'][d['valid']==0.]==0.)
 for j,s in enumerate(json.load(open(dest/'cameras.json'))):
  assert d['lenses'][j]==s['n']
  a=np.load(dest/s['camera_path'],allow_pickle=False)
  assert np.allclose(a['K'],s['K']) and np.allclose(a['R'],s['R'])
  assert abs(np.linalg.det(a['R'])-1.)<1.e-8 and np.linalg.norm(a['R']@a['C']+a['t'])<1.e-9
  assert a['face_weight'].shape==(len(f),) and a['vertex_weight'].shape==(len(v),)
  assert np.all(a['face_weight'][a['face_visibility']==0]==0)
  assert sha(s['path'])==s['source_sha1']
  # Use a second implementation to check all 3D projections, including pixel-centre convention.
  q=p@a['R'].T+a['t']
  xy=q[:,:2]/q[:,2:3]
  sq=np.sum(xy*xy,axis=1,keepdims=True)
  xy*=1.+(a['D'][0]+a['D'][1]*sq)*sq
  px=xy*a['K'][0,0]+a['K'][:2,2]
  uv=(px+.5)/[a['w'],a['h']];uv[:,1]=1.-uv[:,1]
  assert np.allclose(uv,d['uv'][:,j],atol=2.e-7)
  assert np.allclose(q[:,2],d['z_cam'][:,j],atol=2.e-5)
  print('verified',s['n'],s['w'],s['h'],s['fit_count'],round(s['fit_median_px'],3),flush=True)

if __name__=='__main__':
 if 'check' not in sys.argv:records();package()
 check()
