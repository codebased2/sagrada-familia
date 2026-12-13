"""Walking in from a standing start, 120 Hz scan transfer at 1/2 production frame rate."""
from retarget import *
def crossfloor(actor,take,f0,k0):
    n=45
    ids=np.arange(f0,f0+10*n,10)
    raw=sample(take,'travel')
    data=solve(actor,take,ids,mode='travel')
    v,_=body(actor)
    co=data['co'];head=data['head']
    # Aim toward the gallery as the window comes into view.
    for i,(q,h) in enumerate(zip(co,head)):
        shift=q-h
        w=bias(v[:,2],.8,.908)*(1.-bias(abs(v[:,0]),.096,.142))
        rot=R.from_euler('xz',[-.157*bias(i,4,17),.156*bias(i,6,23)])
        q+=(rot.apply(shift)-shift)*w[:,None]
    height=np.percentile(co[:,:,2].max(axis=1),97)
    co[:,:,:2]-=raw['root'][f0+10*k0,:2]/(np.percentile(raw['head'][:,2],99)/.934)
    co[:]/=height
    # Feet move relative to the pelvis from the original motion.
    co[:,:,2]-=co[:,:,2].min(axis=1)[:,None]
    print(actor,np.round(co[::8].mean(1),3),height)
    np.savez(output/'travessa.npz',**data)
if __name__=='__main__':crossfloor('woman-in-casual-clothes','82_08',1192,17)
