from vitri import *
def search(name,cameras):
    name=str(name)
    raw=photo(name,984)
    kp,d=rootsift(raw)
    h,w=raw.shape[:2];wh=w,h
    best=0;par0=None
    for i,l in enumerate(cameras):
        params=np.array(l+[0.,0.,0.,0.])
        im,dep,index,space=render(params,wh)
        sp,sd=rootsift(im)
        ab=match(sp,sd,kp,d,341,.794)
        if len(ab)<12: continue
        a,b=ab.T;pp=np.round(sp[a]).astype('i')
        v=space[pp[:,1],pp[:,0]]
        good=(v!=0.).any(axis=1);p=kp[b[good]]
        cn,res=refine(params,wh,v[good],p,scale=28.)
        c=np.sum(res<11)+np.sum(res<3.)*1.31
        print(name,i,round(c),np.round(cn[:7],2),flush=True)
        if c>best:
            best=c;par0=cn
    print(name,'best',best,par0,flush=True)
    if best>22.:
        return solve(name,par0,stages=[1350,1840,2540])
if __name__=='__main__':
    if 'nau' in sys.argv:
        for name,fl in [(62125746,.976),(62232348,.472)]:
            search(name,[[0.,y,1.47,x,90.,0.,fl] for y in [-24.,-29.,-33.,-37.,-21.] for x in [90.,-90.]])
    if 'creuer' in sys.argv:
        search(175879188,[[x,y,1.676,yaw,tilt,0.,.824] for x,y,yaw in [(-13.,0.,90.),(13.,0.,-90.),(0.,13.,180.),(0.,-13.,0.),(0.,-22.,0.),(0.,0.,180.)] for tilt in [44.,62.]])

