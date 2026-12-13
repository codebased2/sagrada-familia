from pathlib import Path
import cv2, numpy as np, math,json
ex={}
for p in sorted(Path('surf').glob('*.hdr')):
 a=cv2.imread(str(p),-1);h,w=a.shape[:2];a=a[:h//2]
 l=a[:,:,1];v,u=np.unravel_index(l.argmax(),l.shape)
 m=float(np.median(l));a=cv2.resize(a,(690,173),interpolation=cv2.INTER_AREA)
 adj=np.clip(a*.36/m,0,1e4)
 disp=np.uint8(255*(adj/(1+adj))**.45)
 cv2.imwrite('qa/'+p.stem+'.jpg',disp)
 ex[p.stem]=[round(m,4), round(float(l[v,u]),1),round(float((.5-u/w)*360),2), round(float((.5-v/h)*180),2)]
 print(p.stem,ex[p.stem])
Path('surf/light.json').write_text(json.dumps(ex))
