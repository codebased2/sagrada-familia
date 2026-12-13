from projectset import *
dest=ROOT/'delivery'
def validate(s):
 # Fresh scale and stricter descriptor ratio. This is an internal cross-check, not an external survey.
 path=s['path'];n=s['n'];a=np.load(fitfile(n))
 native=np.asarray([s['w']/a['w'],s['h']/a['h']])
 e=np.linalg.norm(project(a['X'],s['params'],s['w'],s['h'])[:,:2]-(a['Y']+.5)*native+.5,axis=1)
 t=dict(fit_count=len(e),fit_median_px=float(np.median(e)),fit_p90_px=float(np.percentile(e,90)))
 try:
  size=1367 if n!=GPUSED else 1721
  W,H=worksize(s)[-2:];sc=size/max(W,H)
  w,h,q,mask0=setup(s,sc=sc)
  obs=cv2.resize(workimg(s),(w,h),interpolation=cv2.INTER_AREA)
  idx,z,bary=raster(q,w,h)
  pred=sample_atlas(idx,bary)
  idx[mask0<192]=-1
  X,Y,quality,err=matches(obs,pred,idx,z,bary,7.9,ratio=.805,nfeat=11700)
  r=dict(check_side_px=size, check_count=int(len(err)),check_median_px=float(np.median(err)),check_p90_px=float(np.percentile(err,90)))
  t.update(r)
 except Exception as e:print('check',n,repr(e))
 return t
def pack(s,xyz,N,area):
 n=s['n'];q0=project(v,s['params'],s['w'],s['h'])
 uvp=(q0[:,:2]+.5)/[s['w'],s['h']];uvp[:,1]=1.-uvp[:,1]
 uvp[q0[:,2]<.8]=-1.
 W,H=worksize(s)[-2:];scale=min(1.,3991/max(W,H))
 w,h,q,mask0=setup(s,sc=scale,limit=3991)
 cp,L=xyz_cam(s,scale)
 ids,z,b=raster(q,w,h,needbary=False)
 c=incidence(xyz,N,s)
 vis=np.zeros(len(f),'B');fw=np.zeros(len(f),'f');vw=np.zeros(len(v),'f')
 lib.visibility(w,h,len(f),len(v),ptr(L),ptr(cp),ptr(f),ptr(z),ptr(mask0),ptr(c),ptr(vis),ptr(fw),ptr(vw))
 assert np.isfinite(uvp).all() and (vw>=0).all() and (fw>=0).all() and np.max(fw)<=1.0001
 valid=fw>.025
 covered=float(area[valid].sum())
 s.update(dict(raster_w=w,raster_h=h,visible_tris=int((vis>0).sum()),weighted_tris=int(valid.sum()),sum_area_m2=covered,source_sha1=sha(s['path'])))
 np.savez_compressed(dest/f'cameras/{n}.npz',**s,vertex_uv=uvp.astype('f'),vertex_z=q0[:,2].astype('f'),vertex_weight=vw,face_visibility=vis,face_weight=fw)
 print(n,round(covered),np.percentile(fw[valid],[10,50,90]),s['fit_count'],round(s['fit_median_px'],2),s.get('check_count'),round(s.get('check_median_px',0.),2),flush=True)
def build():
 xyz,N,area=geom();out=[];table=[]
 for n in direct|study:
  s=spec(n);s.update(validate(s));pack(s,xyz,N,area)
  out.append({k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in s.items()})
  table.append({k:round(v,4) if isinstance(v,float) else v for k,v in s.items() if not isinstance(v,np.ndarray)})
 (dest/'cameras.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
 with open(dest/'cameras.csv','w') as g:
  writer=csv.DictWriter(g,fieldnames=list(dict.fromkeys(k for a in table for k in a.keys())))
  writer.writeheader();writer.writerows(table)
if __name__=='__main__':build()
