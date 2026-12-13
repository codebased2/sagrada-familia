from pathlib import Path
import cv2 as cv, numpy as np, json
cv.setNumThreads(4)
base=Path('../outputs/Stills')
shots=json.load(open('qa/mirada/shots.json'))
def edge(im):
 im=cv.GaussianBlur(im,(5,5),1.1)
 x=cv.Sobel(im,cv.CV_32F,1,0)
 y=cv.Sobel(im,cv.CV_32F,0,1)
 return np.log1p(cv.magnitude(x,y))
for s in shots:
 if not (Path('qa/mirada')/(s['key']+'-clean.png')).exists() or (base/s["mask"]).stat().st_mtime<(Path('qa/mirada')/(s['key']+'-clean.png')).stat().st_mtime:continue
 a,b=[edge(cv.imread(str(base/s[key]),0)) for key in ['final','mask']]
 assert a.shape==b.shape==(2160,3840)
 scores=[]
 for y in range(0,2160,540):
  for x in range(0,3840,640):
   ex=b[y:y+540,x:x+640]
   pat=a[y+16:y+524,x+16:x+624]
   if np.std(ex)<.25 or np.std(pat)<.25:continue
   mat=cv.matchTemplate(ex,pat,cv.TM_CCOEFF_NORMED)
   _,hi,_,(dx,dy)=cv.minMaxLoc(mat)
   if hi<.06:continue
   scores.append([dx-16,dy-16,round(hi,2)])
 if len(scores):
  print(s['idx'],s['key'],'tiles',len(scores),'median',np.median(scores,axis=0).round(2),'top',sorted(scores,key=lambda x:-x[2])[:3],flush=True)
 else:print('Warning',s['idx'])
