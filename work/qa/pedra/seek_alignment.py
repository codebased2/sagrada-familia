from upper_fit import *
p,n,t,lo,h,u=prepare()
for k,seed in enumerate([seeds[0],np.array([.0,.02,.0,.1,-.3,-1.5,.0]),np.array([.0,.02,.0,.1,-.3,-2.5,.0])]):
 a=seed
 for j in range(6):
  b=solve(p,n,lo,t,a,fscale=.084,iterations=44,mode='hybrid')
  print(k,j,'a',b.round(5),'change',round(np.linalg.norm(b-a),5),'low',stats(t,lo,b).round(4),'high',stats(u,qhi,b).round(4),flush=True)
  if np.linalg.norm(b-a)<.0005:break
  a=b
 np.save(T/f'verified_{k}.npy',b)
