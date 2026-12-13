from tall_lens import *
n=52169149;w,h=getimage(n,940).shape[::-1];P,seed=extra[n];X=points3;Y=np.array(P)
def solve(seed0):
 p0=params0(n,seed0)
 s=np.array([9.,9.,.62,.26,.26,.26,.34,.014,.196,.092,.105])
 def fn(p):
  q=project(X,p,w,h)
  return np.r_[(q[:,:2]-Y).ravel(),(p-p0)/s*8.]
 p=least_squares(fn,p0,x_scale=s,loss='soft_l1',f_scale=8.,max_nfev=320).x
 print('start',p,'err',np.rint(np.median(abs(fn(p)[:len(Y)*2]))),flush=True)
 return p
def tie(p0):
 p=p0.copy()
 for size,tol,r in [(2350,.047,.89),(2450,.022,.91),(3200,.013,.907),(3840,.008,.908)]:
  obs=getimage(n,size);hh,ww=obs.shape
  q=project(v,p,ww,hh)
  x0,y0=int(ww*.212),int(hh*.497);x1,y1=int(ww*.94),int(hh*.855)
  q[:,:2]-=[x0,y0]
  ids,z,b=raster(q,x1-x0,y1-y0);test=sample_atlas(ids,b)
  try:ties=matches(obs[y0:y1,x0:x1],test,ids,z,b,tol*size,r,nfeat=11800)
  except Exception as e:print(e);return False
  ties[1][:]+=np.array([x0,y0])
  q,e=fit(p,p0,ties,ww,hh,fscale=2.3 if tol>.03 else 1.67,level=3)
  print('next',len(e),np.percentile(e,[30,50,85]),q,flush=True)
  if len(e)<10 or np.median(e)>7.5:return False
  p=q
  np.savez('upper/52169149-ties.npz',params=p,prior=p0,w=ww,h=hh,X=ties[0],Y=ties[1],error=e,quality=ties[2])
 compare(n,p,940,'upper')
 return True
if __name__=='__main__':
 for C in [[112.,-41.,2.],[129.,-55.,2.],[86.,-28.,2.],[87.,-55.,1.],[118.,-25.,.8]]:
  if tie(solve(C+[38.,.1,12.,0.,31.,0.,.24])):break
