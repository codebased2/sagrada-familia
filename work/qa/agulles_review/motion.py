import cv2 as cv, numpy as np
cv.setNumThreads(3)
f=cv.VideoCapture('../CampanesAO.mp4')
old=None
data=[]
for i in range(397,527):
 ok,im=f.read()
 if not ok:break
 frame=cv.cvtColor(im,cv.COLOR_BGR2GRAY)
 if old is not None:
  initial=cv.goodFeaturesToTrack(old, 2000, .005, 12)
  end,ok,err=cv.calcOpticalFlowPyrLK(old,frame,initial,None,winSize=(21,21),maxLevel=4)
  viable=(ok[:,0]>0)&(err[:,0]<21)
  src=initial[viable,0];target=end[viable,0]
  delta=(target-src)
  magn=np.linalg.norm(delta,axis=1)
  warp,ins=cv.estimateAffinePartial2D(src,target,ransacReprojThreshold=3)
  scale=np.hypot(warp[0,0],warp[1,0])-1
  rot=np.degrees(np.arctan2(warp[1,0],warp[0,0]))
  orig=np.float32([720,405,1])
  x,y=warp@orig-orig[:2]
  med=np.median(magn);p90=np.percentile(magn,90)
  mad=np.mean(cv.absdiff(old,frame))
  data.append([i,mad,np.mean(frame),scale*100,rot,x,y,med,p90,ins.mean()])
 old=frame
np.savetxt('motion.tsv',np.array(data),fmt=['%d']+['%.3f']*9,header='frame\tdiff\tbrightness\tscale%\troll\tdx\tdy\tmed\tp90\tinliers',delimiter='\t')
