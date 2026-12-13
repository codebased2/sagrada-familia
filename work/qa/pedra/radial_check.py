from upper_validation import *
def investigation(P,sources):
 x,y,z=P.T;idx,err,frac=sections(P)
 for l,u in [(31,34),(34,37),(38,41),(41,44),(44,47),(47,50),(50,53)]:
  sel=(frac<.7)&(x>=34.5)&(z>=l)&(z<u)&(abs(y)>4.5)
  if sel.any():print(sources,l,sel.sum(),'X',np.percentile(x[sel],[10,50,90]).round(2),'R',np.percentile(err[sel],[10,50,90]).round(2))
if __name__=='__main__':
 a=np.load(T/'consensus26.npz');P=a['P'];p=a['peak']
 pts=np.load('../../guests/survey.npy')
 investigation(v,'9of9')
 investigation(pts[(pts[:,0]>33.)&(pts[:,0]<40.)&(abs(pts[:,1])<19.)],'lidar')
 investigation(P[a['count']>=3],'stereo')
 for n in ('76779066','175879185','24232361'):
  g=np.load(T/f'pair51-Sf_gp-{n}.npz');investigation(g['xyz'][g['gap']<.08],n)
