from fit521 import *
a=np.load('upper/52169149-ties.npz');P=np.array(extra[n][0]);p0=a['prior'];ap=np.r_[p0[:6],.83,0,.355,0.,0.]
s=np.array([16.,14.,1.3,.15,.18,.19,.136,.026,.122,.048,.055])
def refit(p0,X0,Y0,w0,h0):
 def fn(p):
  near=(project(X0,p,w0,h0)[:,:2]-Y0)
  anchor=(project(tips,p,w,h)[:,:2]-P[:4])
  return np.r_[near.ravel(),np.tile(.36*anchor.ravel(),4),(p-ap)/s*3.8]
 p=least_squares(fn,p0,x_scale=s,loss='soft_l1',f_scale=2.1,max_nfev=190).x
 e=np.linalg.norm(project(X0,p,w0,h0)[:,:2]-Y0,axis=1)
 print('solution',p,np.percentile(e,[35,50,75,90]),'tips',np.round(project(tips,p,w,h)[:,:2]-P[:4]),flush=True)
 return p,e
def run():
 p,_=refit(p0,a['X'],a['Y'],a['w'],a['h'])
 for size,tol,rat in [(2450,.045,.86),(2860,.024,.87),(3520,.019,.89),(3917,.015,.91)]:
  obs=getimage(n,size);hh,ww=obs.shape
  q=project(v,p,ww,hh)
  x0,y0=int(ww*.212),int(hh*.497);x1,y1=int(ww*.94),int(hh*.855)
  q[:,:2]-=[x0,y0]
  ids,z,b=raster(q,x1-x0,y1-y0);test=sample_atlas(ids,b)
  try:ties=matches(obs[y0:y1,x0:x1],test,ids,z,b,tol*size,rat,nfeat=15100)
  except Exception as e:print(e);return
  X1=ties[0];Y1=ties[1]+np.array([x0,y0])
  print('ties',len(X1),np.percentile(X1,[5,95],axis=0),flush=True)
  q,e=refit(p,X1,Y1,ww,hh)
  if len(e)<10 or np.median(e)>6.:break
  p=q
  np.savez('upper/52169149-anchor.npz',params=p,prior=p0,w=ww,h=hh,X=X1,Y=Y1,error=e,quality=ties[2])
 compare(n,p,940,'anchor')
if __name__=='__main__':run()
