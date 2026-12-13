import cv2,numpy as np,random
cv2.ocl.setUseOpenCL(False)
cv2.setNumThreads(2)
cap=cv2.VideoCapture('../CimalD.mp4')
allims={}
while True:
 ok,im=cap.read()
 if not ok: break
 idx=len(allims)+1219
 allims[idx]=im
 cv2.imwrite('%d.png'%idx,im)
for start in [1228,1249,1269]:
 ims=[]
 for i in range(start,start+16):
  im=cv2.resize(allims[i],(391,220),interpolation=cv2.INTER_AREA)
  cv2.putText(im,'%d'%i,(6,20),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,255,255),1,cv2.LINE_AA)
  ims.append(im)
 cv2.imwrite('strip_%d.png'%start,np.vstack([np.hstack(ims[i:i+4]) for i in range(0,16,4)]))
rng=random.Random(1563084936)
print([rng.randint(i,i+14) for i in range(1219,1280,15)])
