import numpy as np, json,cv2,collections
geo=json.load(open('city/parts.json'))
B=np.array(geo['basis']);O=np.array(geo['origin'])
def uv(local):return (np.array(local)@B.T+O-[430987,4583894])*[4,-4]+2048
img=cv2.imread('city/color_2025_512.jpg')
out=cv2.warpAffine(img,cv2.getAffineTransform(np.float32(uv([[0,0],[1,0],[0,1]])),np.float32([[530,500],[534,500],[530,496]])),(1060,1060))
for x in range(20,1060,40):
 cv2.line(out,(0,x),(1059,x),(100,190,100),1);cv2.line(out,(x-10,0),(x-10,1059),(100,190,100),1)
 cv2.putText(out,str(int((x-540)/4)),(x-21,498),0,.42,(10,20,255),1,cv2.LINE_AA)
 cv2.putText(out,str(int((500-x)/4)),(530,x),0,.42,(255,255,255),1,cv2.LINE_AA)
cv2.imwrite('qa/align.jpg',out)
for ref,year,floor,xy in geo['parts']:
 center=np.mean(xy,axis=0)
 if abs(center[0])<60 and abs(center[1])<64:print(ref,year,floor,np.round(center,2))
