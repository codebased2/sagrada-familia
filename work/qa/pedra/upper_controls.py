from upper_validation import *
from additional import specupper
def dataset(ppm=39,maxz=50.21):
 a=np.load(T/f'consensus{ppm}.npz');P=a['P'];n=a['count'];q=a['peak'];k=a['mask']
 x,y,z=P.T
 st=[]
 for name in inputs+['72748304']:
  g=np.load(T/f'dense{ppm}-{name}.npz')
  weight=np.clip((g['peak'][k]-.365)/.425,0.,1.)*np.clip((g['diff'][k]-.01)/.18,0.,1.)
  st.append([weight,g['x'][k]-x])
 weights,resids=np.transpose(np.array(st),(1,2,0))
 gain=weights.clip(0,1.)*np.clip(1.-np.abs(resids)/.187,0.,1.)
 second=np.load(T/'consensus26.npz')
 b=np.full(second['mask'].shape,np.nan,'f');b[second['mask']]=second['P'][:,0]
 same=np.abs(cv2.resize(b,(k.shape[1],k.shape[0]),interpolation=cv2.INTER_NEAREST)[k]-x)
 ini=(n>=3)&(q>1.53)&(same<.108)&(x>33.5)&(x<40.91)&(z>=31.75)&(z<maxz)&(np.abs(y)<18.87)
 focal=np.logical_or((gain[:,0]>.08)&(gain[:,1:5].max(axis=1)>.095),(gain[:,2]>.12)&(gain[:,[1,3,4]].max(axis=1)>.125))
 initial=ini&focal
 grid=np.zeros(k.shape,dtype='f');grid[k]=initial
 local=cv2.boxFilter(grid,-1,(7,7))[k]
 sel=initial&(local>.242)
 check=sel&(weights[:,-1]>.16)&(abs(resids[:,-1])<.25)
 drift=gpcheck(P)
 iv=(z>=38.)&(z<=50.)
 for label,mask in [('raw',ini),('diverse',initial),('combined',sel),('side',check)]:
  lo=mask&(z<37.5)&np.isfinite(drift)
  hi=mask&iv
  ok=hi&(weights[:,-1]>.20)
  print(label,mask.sum(),'lo',lo.sum(),'UP',hi.sum(),'delta low',np.round(np.percentile(abs(drift[lo]),[50,75,90,95]),3),'side',ok.sum(),np.round(np.percentile(abs(resids[ok,-1]),[25,50,75,90]),3),flush=True)
  print('lo signed',np.median(drift[lo]),'%.12',np.mean(abs(drift[lo])<.12),'%.25',np.mean(abs(drift[lo])<.25),flush=True)
 return P,sel,k,weights,resids,gain,drift,same,n,q,local
if __name__=='__main__':dataset()
