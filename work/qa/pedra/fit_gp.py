from align import *
source=Path('sources/Sf_gp.jpg')
gp=Path('calibration/Sf_gp-ties.npz')
tips=np.array([[33.566,-15.09,98.466],[33.547,-7.506,107.139],[33.59,7.532,107.114],[33.63,15.,98.466]])
# Uppermost glass beads on each mitre measured at quarter-scale via djpeg. Exclude aerials.
Ytip=4.*(np.array([[187.,504.],[662.,104.],[1579.,105.],[2017.,499.]])+[2672.,196.])+1.5
W,H=26953,30000
def tune(p,xyz,xy,fac):
 sigma=[28,5,1.8,.13,.13,.13,.24,.035,.048,.15,.23]
 apr=np.r_[ray(155.,-2.9,1.8,38.,-5.8,47.,0),lens(42.,.04,-.035,-.26,.08)]
 def resid(a):
  low=(project(xyz,a,W,H)[:,:2]-xy)
  top=(project(tips,a,W,H)[:,:2]-Ytip)
  return np.r_[low.ravel(),(fac*np.tile(top,(36,1))).ravel(),(a-apr)/sigma*12]
 q=least_squares(resid,p,loss='soft_l1',f_scale=13.,max_nfev=140,x_scale=sigma).x
 print('fit',fac,q,'med/p90',np.percentile(np.linalg.norm(project(xyz,q,W,H)[:,:2]-xy,axis=1),[25,50,90]))
 print('tips error native',np.round(project(tips,q,W,H)[:,:2]-Ytip,1))
 return q
def overlay(p,output):
 im=cv2.imread('previews/sfgp-lg.jpg')
 h,w=im.shape[:2]
 src=np.load('../../guests/survey.npy')
 a=src[(src[:,0]>30.)&(src[:,0]<42.)&(abs(src[:,1])<20)&(src[:,2]>31.)&(src[:,2]<108)]
 q=project(a,p,w,h)
 sel=(q[:,0]>0)&(q[:,0]<w-1)&(q[:,1]>0)&(q[:,1]<h-1)
 px=np.rint(q[sel,:2]).astype('i')
 blank=im.copy();blank[px[:,1],px[:,0]]=(30,190,255)
 merged=cv2.addWeighted(blank,.63,im,.37,0.)
 merged=merged[100:2650,1260:3050]
 cv2.imwrite(output,cv2.resize(merged,None,fx=.68,fy=.68,interpolation=cv2.INTER_AREA))
def solve():
 d=np.load(gp);p=d['params'];X=d['X'];Y=(d['Y']+.5)*[W/d['w'],H/d['h']]-.5
 k=(d['error']<2.5)
 print('pts',k.sum(),'median prior',np.median(d['error']))
 best=[]
 for fac in [.15,.4,1.]:
  q=tune(p,X[k],Y[k],fac);best.append(q)
 chosen=best[1]
 overlay(chosen,'projections/gp-points.jpg')
 np.save('calibration/Sf_gp-model.npy',chosen)
if __name__=='__main__':solve()
