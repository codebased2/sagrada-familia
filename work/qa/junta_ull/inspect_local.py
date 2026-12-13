import cv2 as c, numpy as n, random
a=c.VideoCapture('../CotaTreballF.mp4')
frames=[]
while 1:
 ok,img=a.read()
 if not ok:break
 frames.append(img)
a.release()
rng=random.Random(240057)
sample=sorted(rng.sample(range(1162,1219),5))
windows=sorted(rng.sample(range(1162,1212,7),3))
print(sample,windows)
def save(key,arr):
 c.imwrite(str(key)+'.jpg',arr,[c.IMWRITE_JPEG_QUALITY,98])
def sheet(key,which,cols=2,s=.5,xy=(0,0,848,476)):
 x,y,x2,y2=xy
 row=[];rows=[]
 for i,num in enumerate(which):
  pic=c.resize(frames[num-1162][y:y2,x:x2],None,fx=s,fy=s,interpolation=c.INTER_AREA if s<1 else c.INTER_NEAREST)
  c.putText(pic,str(num),(1,14),c.FONT_HERSHEY_SIMPLEX,.55,(0,0,0),3)
  c.putText(pic,str(num),(1,14),c.FONT_HERSHEY_SIMPLEX,.55,(240,240,240),1)
  row.append(pic)
  if len(row)==cols:rows.append(n.hstack(row));row=[]
 if row: rows.append(n.hstack(row+[n.zeros_like(pic)]*(cols-len(row))))
 save(key,n.vstack(rows))
for num in sample:save(num,frames[num-1162])
for i,num in enumerate(windows):sheet('win'+str(i),range(num,num+8),2,.66)
for i in range(4):sheet('speed'+str(i),range(1162+i*15,min(1219,1177+i*15)),3,.47)
