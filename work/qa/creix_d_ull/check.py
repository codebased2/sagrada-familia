import cv2,numpy as np
cv2.ocl.setUseOpenCL(False)
cv2.setNumThreads(2)
get=lambda i: cv2.imread(f'{i}.png',0)
for i in [1234,1235,1237,1240,1245,1246,1247,1284,1288,1289,1291]:
 im=get(i).astype(float)
 x0,x1=(0,150) if i!=1240 else (610,780)
 m=im[:,x0:x1].mean(1)
 di=np.diff(m)
 inds=np.argsort(abs(di[:{1234:264,1235:244,1237:214,1240:197,1245:104,1246:104,1247:94}.get(i,270)]))[-3:]+1
 print(i, [(int(j),round(m[j-1],2),round(m[j],2)) for j in inds])
for i in range(1269,1277):
 im=get(i)
 aft=get(i+1)
 for key,(x1,y1,x2,y2) in {'roof':(260,50,516,136),'city':(635,100,769,396)}.items():
  mask=np.zeros_like(im)
  mask[y1:y2,x1:x2]=255
  p=cv2.goodFeaturesToTrack(im,100,.025,6,mask=mask)
  q,s,e=cv2.calcOpticalFlowPyrLK(im,aft,p,None,winSize=(21,21),maxLevel=3)
  r,t,f=cv2.calcOpticalFlowPyrLK(aft,im,q,None,winSize=(21,21),maxLevel=3)
  good=(np.linalg.norm(r-p,axis=2)<1.0)&(s==1)&(t==1)
  if np.any(good):print(i,key,good.sum(),np.median((q-p)[good],axis=0).round(2))
for i in range(1287,1296):
 im=get(i)
 print(i,round(im[84:148,383:399].mean(),2),round(im[84:148,85:125].mean(),2))
