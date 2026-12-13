from align_control import params,origin,transform,inv_transform
from export_upper import *
from delivery.upper import upper_lens as lens
import shutil
def export():
 rows=np.load('upper/validated.npy')
 assert rows.shape==(8,9)
 a=rows[0,2:]
 assert np.max(abs(rows[:3,2:]-a))<2e-4
 A,d,s=params(a)
 b=origin+d-s*A@origin
 T0=np.eye(4);T0[:3,:3]=s*A;T0[:3,3]=b
 J=np.linalg.inv(T0)
 folder=dest/'icgc';folder.mkdir(exist_ok=True)
 np.savez(dest/'transform.npz',portal_to_icgc=T0,icgc_to_portal=J,rotation=A,translation=b,scale=s,parameters=a,origin=origin,cv_parameters=rows[3:,2:])
 shutil.copyfile('upper/validated.csv',dest/'registration.csv')
 cam=json.load(open(dest/'cameras.json'))
 for i,r in enumerate(cam):
  n=r['n'];K=np.asarray(r['K']);D=np.asarray(r['D'])
  C=s*A@r['C']+b;R=np.asarray(r['R'])@A.T;t=-R@C;Pa=K@np.column_stack((R,t))
  np.savez(folder/f'{n}.npz',K=K,D=D,R=R,C=C,t=t,P=Pa,**{k:r[k] for k in ('w','h','path','n','source_sha1')})
 print('T',T0,flush=True)

def cloud():
 p,sel,k,wt,dx,gain,drift,same,n,q,local=dataset(maxz=53.1)
 icgc=lens.to_icgc(p)
 sel&=(icgc[:,2]>=38.)&(icgc[:,2]<=50.)
 p=p[sel];P=icgc[sel]
 wt,dx,gain,same,n,q,local=[a[sel] for a in (wt,dx,gain,same,n,q,local)]
 uv=[];depth=[];valid=[]
 for name in order:
  xy,z=lens.project(P,name,True);src=lens.calib(name)
  norm=(xy+.5)/[src['w'],src['h']]
  ok=((norm>.007)&(norm<.993)).all(axis=1).astype('f')
  if name==side:ok*=glare(norm[:,0],norm[:,1])
  norm[:,1]=1.-norm[:,1]
  valid.append(ok);uv.append(norm.astype('f'));depth.append(z.astype('f'))
 valid=np.stack(valid,axis=1);uv=np.stack(uv,axis=1);depth=np.stack(depth,axis=1)
 gain0=np.clip(q/3.5,0.,1.)*np.sqrt(local)
 gainall=np.column_stack((gain0,gain))*valid
 strict=(wt[:,-1]>.16)&(np.abs(dx[:,-1])<.25)&(valid[:,-1]>.995)&(np.sum(gainall[:,1:-1]>.10,axis=1)>=3)&(gainall[:,0]>.16)&(same<.08)
 tower,rad,off=sections(P)
 np.savez_compressed(dest/'controls_icgc.npz',xyz=P,xyz_portal=p,uv=uv,z_cam=depth,lenses=np.asarray(order),strict=strict,
   match_weight=gainall.astype('f'),valid=valid.astype('f'),votes=n.astype('B'),tower=tower.astype('B'),section_delta_m=rad.astype('f'),offset_y_scaled=off.astype('f'))
 rows=[]
 for a in [38,41,44,47]:
  b=a+3
  z=(P[:,2]>=a)&(P[:,2]<b)
  central=z&(off<.7)&(P[:,0]>34.5)
  rows.append(dict(zlo=a,zhi=b,points=z.sum(),strict=(strict&z).sum(),core=central.sum(),**scores(rad[central],'section_delta_m')))
 writecsv(dest/'support_icgc.csv',rows)
 print('points',len(P),'strict',strict.sum(),rows,flush=True)
def verify():
 d=np.load(dest/'controls_icgc.npz',allow_pickle=False)
 a=np.load(dest/'transform.npz')
 assert np.max(abs(a['portal_to_icgc']@a['icgc_to_portal']-np.eye(4)))<1.e-12
 p=d['xyz_portal'];P=d['xyz'];assert np.max(abs(lens.to_portal(P)-p))<1.e-10
 assert np.all((P[:,2]>=38.)&(P[:,2]<=50.))
 for i,name in enumerate(d['lenses']):
  src=lens.calib(name);s=specupper(name)
  pix,z=lens.project(P,name,True);uv,ok=lens.photo_uv(P,name)
  original=project(p,s['params'],s['w'],s['h'])
  pix_err=np.max(np.linalg.norm(original[:,:2]-pix,axis=1))
  assert pix_err<1.e-8 and np.allclose(z,d['z_cam'][:,i]) and np.allclose(uv,d['uv'][:,i],atol=1.e-7)
  assert np.allclose(z,original[:,2]*a['scale'])
  un=lens.unproject(pix[ok],P[ok,0],name)
  inv_err=np.max(np.linalg.norm(un-P[ok],axis=1))
  print('ICGC camera',name,'maximum pixel difference',pix_err,'inverse error in m',inv_err,flush=True)
  assert inv_err<1.e-6
if __name__=='__main__':
 if 'check' not in sys.argv:export();cloud()
 verify()
