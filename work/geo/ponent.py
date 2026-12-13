"""Fit paired dimensions to crest median on the Passion façade. Returns above church datum."""
import numpy as np
from pathlib import Path
xyz=np.loadtxt(next(Path('geometry/survey').glob("*.xyz")))
x=np.abs(xyz[:,1]);d=-xyz[:,0]-35.45;z=xyz[:,2]
def cross_section(i):
 m=(abs(x-i)<.79)
 return [(t,round(np.percentile(z[q],22),2),round(np.percentile(d[q],93),2),round(np.percentile(z[q],82),2))for t,low,high in [('L',24.9-i*.612,27.511-i*.514),('U',36.49-.74*i,40.4-.62*i)] for q in [m&(d>6.53)&(z>low)&(z<high)] if q.sum()>2]
for i in range(0,23,2):print(i,cross_section(i))
for i in [2,5,8,13,16,19,21,23]:
 print(i,'uprights',[(round(np.percentile(x[q],50),2),round(np.percentile(d[q],56),2),round(.5*np.ptp(x[q]),2),round(.5*np.ptp(d[q]),2),np.sum(q))for u,w in [(9.4-.222*i,15.69-.166*i),(16.5-.212*i,14.987-.213*i),(22.25-.291*i,11.901-.216*i)] for q in [(abs(z-i)<1.214)&(abs(x-u)<1.6)&(abs(d-w)<1.56)] if q.sum()>2])

