from pathlib import Path
import cv2 as cv
import numpy as np
import json
cv.setNumThreads(4)
base=Path('../outputs/Stills')
shots=json.load(open('qa/mirada/shots.json'))
def match(s,limit=1800):
 a,b=[cv.imread(str(base/s[key]),0) for key in ['final','mask']]
 assert a.shape==b.shape==(2160,3840)
 if not (Path('qa/mirada')/(s['key']+'-clean.png')).exists() or (base/s["mask"]).stat().st_mtime<(Path('qa/mirada')/(s['key']+'-clean.png')).stat().st_mtime:return
 def detail(im):
    area=cv.resize(im,(limit,round(limit*9/16)),interpolation=cv.INTER_AREA)
    norm=cv.createCLAHE(clipLimit=2.,tileGridSize=(16,9)).apply(area)
    return cv.SIFT_create(nfeatures=9000,contrastThreshold=.016).detectAndCompute(norm,None)
 ak,ad=detail(a);bk,bd=detail(b)
 match=cv.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=56))
 pairs=match.knnMatch(ad,bd,k=2)
 good=[n for n,r in pairs if n.distance<.8*r.distance]
 if len(good)<4:print('Check',s['idx']);return
 aa=np.float32([ak[n.queryIdx].pt for n in good]);bb=np.float32([bk[n.trainIdx].pt for n in good])
 M,valid=cv.estimateAffinePartial2D(aa,bb,ransacReprojThreshold=2.5)
 if M is None:print('No matrix',s['idx']);return
 pix=(bb-aa)[valid.ravel()>0]*3840/limit
 print(s['idx'],s['key'],'matches',len(pix),'median px',np.median(pix,axis=0).round(2),'scale',round(M[0,0],5),'[90th %ile]',round(np.percentile(np.linalg.norm(pix,axis=1),90),2),flush=True)
for s in shots:match(s)
