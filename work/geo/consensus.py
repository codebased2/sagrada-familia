from arca import *
from scipy.ndimage import gaussian_filter, median_filter, distance_transform_edt
def sat(x):return x.clip(0,1)
def box(val,r=1):
    return cv2.boxFilter(val,-1,(2*r+1,2*r+1))
def meanfill(v,w,r=2.):
    return gaussian_filter(v*w,r)/np.maximum(1e-7,gaussian_filter(w,r))
def fuse(a,names):
    orig,order=a.original()
    obs=[np.load(dst/(a.key+'-'+n+'.npy'),mmap_mode='r') for n in names]
    confidence=np.zeros_like(orig);consensus=np.zeros_like(orig);n0=np.zeros_like(orig)
    for j in range(0,a.h,116):
        rows=slice(j,j+116)
        X,S,D,K=np.stack([o[rows] for o in obs],2).astype('f').transpose(3,0,1,2)
        O=orig[rows,None] if False else orig[rows,:,None]
        quality=sat((S-.371)/.371)*(.214+.786*sat((D-.007)/.24))*sat((K+.012)/.071)
        quality*=np.array([.979,.916,.934,.85,.79,.719,.836,.785][:len(names)],'f')
        prior=np.where(O>34.,1.-sat(abs(X-O)/.288)**2,0.)
        vweights=[]
        for k in range(len(names)):
            narrow=sat(1.-np.square((X-X[...,k:k+1])/.197))
            votes=(narrow*quality).sum(axis=2)
            trust=.217+.783*sat(quality[...,k]*4.91)
            vweights.append(trust*(votes+prior[...,k]*.297))
        bestidx=np.argmax(np.stack(vweights,2),axis=2)
        opt=np.take_along_axis(X,bestidx[...,None],axis=2)
        ww=quality*sat(1.-np.square((X-opt)/.179))
        den=ww.sum(axis=2)
        val=np.sum(ww*X,axis=2)/np.maximum(.0001,den)
        cnt=np.sum(ww>.098,axis=2)
        final=(den-.163)*(.443+.557*sat(cnt-1.))
        final*=sat(.52+sat((val-34.35)/.533)*.48)
        consensus[rows]=val
        confidence[rows]=sat(final/1.858)
        n0[rows]=cnt
    q=confidence
    # A matching neighbourhood suppresses isolated false correspondences.
    mask=(q>.076)&(consensus>34.353)&(consensus<43.75)
    x=np.where(mask,consensus,orig)
    centre=cv2.medianBlur(x,5)
    q*=sat(1.07-abs(x-centre)/.285)
    verified=(q>.254)&(n0>=2)
    q*=sat(box(verified.astype('f'),4)*2.375+.12)
    a.plot('three',consensus,sat(q*1.842))
    for label,valid in [('inlier',(n0>=3)&(q>.53)),('overlap',(n0>=2)&(q>.287)),('all',(q>.143))]:
        take=(orig>34.48)&valid
        diff=consensus[take]-orig[take]
        print(label,int(valid.sum()),int(take.sum()),np.round(np.percentile(diff,[10,50,90]),3),round((abs(diff)<.15).mean(),3))
    # Use the original survey as an anchor where it is available.
    support=(q>.215)&(n0>=2)
    z=a.z0-(np.arange(a.h,dtype='f')[:,None]+.5)/a.ppm
    old=(orig>34.384)&(z<38.17)
    agreed=old&support&(abs(consensus-orig)<.218)
    # Preserve interlocking surfaces. Do not average across edge depth discontinuities.
    delta=(consensus-orig)*agreed
    d=meanfill(delta,agreed*q,1.315)*sat(box((agreed*q).astype('f'),2)*3.43)
    final=np.where(old,orig+.764*d,0.)
    strong=(q>.376)&(n0>=2)&(consensus>34.57)&(consensus<43.68)
    lift=meanfill(consensus,strong*q,.884)
    final=np.where((~old)&strong,lift,final)
    a.plot('support',final,(final>34).astype('f'))
    np.savez(dst/(a.key+'-result.npz'),x=consensus,q=q,n=n0.astype('B'),orig=orig,epoch=final,adjust=d)
    return final
if __name__=='__main__':
    a=Frustum(int(sys.argv[1]));fuse(a,names)

