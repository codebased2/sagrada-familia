import cv2, numpy as np
from pathlib import Path
out=Path('qa/crypt-screening')
def check(name,start,end,seqs):
 cap=cv2.VideoCapture('qa/'+name+'.mp4')
 frames={}
 for k in range(start,end+1):
  ok,bgr=cap.read()
  if not ok: break
  frames[k]=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY)
 cap.release()
 metrics=[]
 for i in range(start,end):
  f=frames[i]
  p=cv2.goodFeaturesToTrack(f,800,0.01,8,blockSize=5)
  kw=dict(winSize=(19,19),maxLevel=3)
  q,ok,_=cv2.calcOpticalFlowPyrLK(f,frames[i+1],p,None,**kw)
  r,ok2,_=cv2.calcOpticalFlowPyrLK(frames[i+1],f,q,None,**kw)
  good=(ok[:,0]>0)&(ok2[:,0]>0)&(np.linalg.norm((r-p)[:,0,:],axis=-1)<1.25)
  d=(q-p)[good,0,:]
  med=np.median(np.linalg.norm(d,axis=1))
  metrics.append([i,np.sum(good),np.median(d[:,0]),np.median(d[:,1]),med])
 M=np.array(metrics)
 np.savetxt(out/(name+'-motion.csv'),M,fmt=('%d','%d','%.3f','%.3f','%.3f'),delimiter=',',header='source_frame,n_tracks,median_dx,median_dy,median_displacement',comments='')
 for a,b in seqs:
  segment=M[(M[:,0]>=a)&(M[:,0]<b)]
  print(a,b,'MEDIAN,MIN,MAX',np.percentile(segment[:,-1],[50,0,100]).round(1),'min tracks',segment[:,1].min(),'per frame',segment[:,-1].round(1))
check("PeoW",71,116,[(81,89),(106,114),(89,100)])
check("MargesS",186,269,[(204,212),(248,256),(186,201),(258,269)])
