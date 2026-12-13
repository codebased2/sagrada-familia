import cv2 as c,numpy as n
v=c.VideoCapture('../CotaTreballF.mp4')
for frame in range(1162,1219):
 ok,img=v.read()
 if frame not in range(1188,1199):continue
 a=n.median(img[:,475:500].astype(float),axis=1)
 delta=a[:,2]-a[:,0]
 ok=delta<0
 segments=[(g[0],g[-1],len(g)) for g in n.split(n.where(ok)[0],n.where(n.diff(n.where(ok)[0])!=1)[0]+1) if len(g)>2]
 print(frame,segments)
 print('base edge near seating',[(j,round(delta[j]),round(a[j,1])) for j in range(330,366,2)] if frame>=1194 else '')
