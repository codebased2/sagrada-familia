from consensus import *
a=Frustum(64)
obs=np.load(dst/(a.key+'-result.npz'))
x,q,n,orig=(obs[k] for k in ('x','q','n','orig'))
X,Y,Z=a.rays(x).transpose(2,0,1)
high=(q>.45)&(n>=2)&(X>35)
cloud=np.c_[X[high],Y[high],Z[high]]
np.save(dst/'upper_points.npy',cloud)
for u in [-11.25,0,11.25]:
 print('MERIDIAN',u)
 xx,y,z=cloud.T
 for k in range(24 if u else 34,46):
    take=(abs(y-u)<2.36)&(abs(z-k)<.57)
    X=xx[take];Y=y[take]
    def val(v):
        subset=X[abs(Y-u-v)<.238]
        return '%.2f'%np.percentile(subset,66) if len(subset)>25 else '    -'
    print(k,len(X),' '.join(val(v) for v in np.arange(-2.,2.1,.5)))
