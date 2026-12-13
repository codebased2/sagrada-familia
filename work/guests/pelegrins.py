"""Two quiet 120 Hz crossing passes for the aisles, CMU subjects 7 and 8.
Keep the travel, stance and suspension of the original slow walks."""
from retarget import *
def pass_at(label,who,take,first,pose,N,look):
    ids=np.arange(first,first+N*6,6)
    data=solve(who,take,ids,mode='travel')
    v,_=body(who)
    co=data['co']
    for i,(q,h) in enumerate(zip(co,data['head'])):
        w=bias(v[:,2],.785,.912)*(1.-bias(abs(v[:,0]),.105,.162))
        rot=R.from_euler('xz',[-.084-.119*bias(i,17,30),look*(.25+.75*bias(i,16,27))])
        q+=(rot.apply(q-h)-(q-h))*w[:,None]
    mid=co[pose,(v[:,2]>.433)&(v[:,2]<.528)].mean(0)
    co[:,:,:2]-=mid[:2]
    co[:,:,2]-=co[:,:,2].min(axis=1)[:,None]
    co[:]/=np.percentile(co[:,:,2].max(axis=1),97)
    print(who,np.round(co[::8].mean(axis=1),3),np.round(np.ptp(co[:,:,0],axis=1).max(),3))
    np.savez(output/(label+'.npz'),**data)
if __name__=='__main__':
    pass_at('retirat','man-in-denim-jacket','07_04',98,26,40,.356)
    pass_at('veure','man-in-casual-clothes','08_04',178,26,40,-.381)
