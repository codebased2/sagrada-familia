from scan_stats import *
from scipy.spatial import cKDTree
from scipy.optimize import least_squares
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
def peaks(vec,a,b,d=.1,sigma=1,cut=.07):
 vals,bins=np.histogram(vec,np.arange(a,b,d))
 smooth=gaussian_filter1d(vals.astype('f8'),sigma)
 inds=find_peaks(smooth,height=max(smooth.max()*cut,3),distance=4)[0]
 return [(round(bins[i]+d/2,2),round(smooth[i]))for i in inds]
def summary_nave():
 for sign in (1,-1):
  print('sign',sign)
  m=usable&(y<-19)&(y>-49)&(x*sign>19)&(x*sign<28)
  for a,b in [(0,7),(7,15),(15,23),(23,27),(27,31),(31,33),(33,35),(35,39),(39,42),(42,45)]:
   g=m&(h>a)&(h<=b);e=x[g]*sign
   print((a,b),g.sum(),np.round(np.percentile(e,[2,15,50,85,98]),2),peaks(e,19,28))
  g=usable&(x*sign>19)&(x*sign<27)&(h>41.)&(h<46)&(y<-12)
  print('peaks',peaks(y[g],-60,-10,.15,2))
 print('roofs')
 for r0,r1 in [(0,4),(4,7.5),(7.5,9),(9,12),(12,17),(17,21.5),(21.5,24),(24,27)]:
  m=usable&(y>-49)&(y<-19)&(abs(x)>r0)&(abs(x)<=r1)&(h>24)
  print((r0,r1),peaks(h[m],24,75,.1,1.5))
def summary_apse():
 cx,cy=0.,23.0;rad=np.hypot(x-cx,y-cy)
 for r0,r1 in [(0,8),(8,10),(10,12),(12,14),(14,16),(16,18),(18,20),(20,22),(22,24),(24,26),(26,28),(28,32)]:
  m=usable&(rad>r0)&(rad<=r1)&(y>23)&(abs(x)<25)&(h>8)&(h<83)
  if m.sum()<5:continue
  print((r0,r1),m.sum(),np.round(np.percentile(h[m],[2,25,50,75,98]),1),peaks(h[m],8,83,.25,1.1,.25))
 print('outer',peaks(rad[usable&(y>23)&(abs(x)<25)&(h>31)&(h<83)],0,32,.1,1.5))
if __name__=='__main__':summary_nave();summary_apse()
