from pathlib import Path
from PIL import Image,ImageOps
from scipy import ndimage as ndi
from scipy.spatial.distance import cdist
import numpy as np
import sys
def segment(k,source='thumb'):
    im=ImageOps.exif_transpose(Image.open(f'{source}/{k}.jpg')).convert('RGB')
    pixels=np.asarray(im,np.float32)/255.
    h,w=pixels.shape[:2];scale=w/500
    chroma=np.ptp(pixels,axis=2)
    mx=pixels.max(axis=2)
    bright=(mx>.65)&(chroma>.28)|(pixels.min(axis=2)>.84)
    bright=ndi.binary_closing(bright,iterations=max(1,round(scale*2)))
    labels,num=ndi.label(bright)
    slices=ndi.find_objects(labels)
    output=[]
    for idx,x in enumerate(slices):
        rr,cc=x
        area=np.count_nonzero(labels[x]==idx+1)/scale**2
        if area<27: continue
        wh=(cc.stop-cc.start)/scale,(rr.stop-rr.start)/scale
        if min(wh)<2:continue
        loc=(cc.stop+cc.start)/(2*scale),(rr.stop+rr.start)/(2*scale)
        output.append([*loc,*wh,area])
    return np.array(output)
if __name__=='__main__':
 for k in [197452338,197452848]:
    pts=segment(k,sys.argv[1] if len(sys.argv)>1 else 'thumb')
    print(k)
    print([(int(x),int(y),int(w),int(h)) for x,y,w,h,a in pts if x>87 and x<385 and y>183])
