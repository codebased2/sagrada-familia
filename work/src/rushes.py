"""Synchronisation guide for the cut. Contact at each second and each major beat."""
import cv2, json, numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from collections import Counter
cv2.setNumThreads(2)
def guide(first,last,shots):
    small={}
    for name in shots:
        folder=Path('render')/name
        for p in folder.glob('[0-9][0-9][0-9][0-9].jpg'):small[int(p.stem)]=p
    if not small:return {}
    return {f:small[min(small,key=lambda t:abs(t-f))] for f in range(first,last+1)}
def captions(im,f):
    cv2.putText(im,'%d'%f,(4,im.shape[0]-6),0,.383,(0,0,0),3,cv2.LINE_AA)
    cv2.putText(im,'%d'%f,(4,im.shape[0]-6),0,.383,(233,233,233),1,cv2.LINE_AA)
def grab(frames,width=280):
    result={}
    for n,m,title in [(1,932,'Provença'),(933,1012,'TardorM'),(1013,1115,'MariaL'),(1116,1161,'SantMarcL'),(1219,1295,'CimalD')]:
        if not any(n<=f<=m for f in frames):continue
        stream=cv2.VideoCapture('qa/'+title+'.mp4')
        for f in range(n,m+1):
            ok=stream.grab()
            if not ok:break
            if f in frames:
                result[f]=cv2.resize(stream.retrieve()[1],(width,round(width*9/16)),interpolation=cv2.INTER_AREA)
        stream.release()
    for f,p in {**guide(1162,1218,['AlcadaB','AlcadaC','AlcadaE']),**guide(1296,1440,['PlacaB','PlacaC','PlacaD'])}.items():
        if f in frames:result[f]=cv2.resize(cv2.imread(str(p)),(width,round(width*9/16)),interpolation=cv2.INTER_AREA)
    return result
def write(frames,dest,width=242,n=4):
    sample=grab(frames,width)
    for f in sample:captions(sample[f],f)
    empty=np.zeros_like(next(iter(sample.values())))
    imgs=[sample.get(f,empty) for f in frames]
    imgs+=[empty]*(-len(imgs)%n)
    grid=np.vstack([np.hstack(imgs[j:j+n]) for j in range(0,len(imgs),n)])
    cv2.imwrite('qa/'+dest+'.jpg',grid)
if __name__=='__main__':
    write([12+j*24 for j in range(32)],'open32')
    write([12+j*24 for j in range(32,60)],'finish28')

