"""Visually compare the 10412 block across multiple ICGC aerials projected to the model datum."""
import cv2,json,numpy as np
from pathlib import Path
from shapely.geometry import Point,Polygon,box
from shapely import union_all
from collections import defaultdict
from sys import argv
ori=json.load(open('city/parts.json'))
ox,oy=ori['origin']
A=np.asarray(ori['basis'])
def crop(file,pitch,bounds,scale):
 x1,y1,x2,y2=bounds
 im=cv2.imread(file)
 w=im.shape[1]
 yy,xx=np.mgrid[0:int((y2-y1)*scale),0:int((x2-x1)*scale)]
 u=xx/scale+x1;v=y2-yy/scale
 a=(w*.5+(A[0,0]*u+A[0,1]*v+ox-430987)*(.5*w/pitch)).astype('f')
 b=(w*.5-(A[1,0]*u+A[1,1]*v+oy-4583894)*(.5*w/pitch)).astype('f')
 return cv2.remap(im,a,b,cv2.INTER_LANCZOS4)
def cross():
 mp=defaultdict(list);years={}
 rect=tuple(map(int,argv[1:5])) if len(argv)>4 else (-90,48,20,146)
 x,y,r,s=rect
 factor=4
 def geo(p):
  return np.rint((np.asarray(p)-[x,s])*[factor,-factor]).astype('i')
 vm=[]
 for key,t,n,p in ori['parts']:
    if any(x<a<r and y<b<s for a,b in p):
        mp[key].append(Polygon(p).buffer(0));years[key]=t
 for j in mp:
    if j.startswith('10412'):
        reg=union_all(mp[j]);print(j[:7],years[j],*[round(t,1) for t in reg.bounds],round(reg.area))
 for yr,pitch in [('1945-1946',800),('1956-1957',800),('1970-1977',400),('1983-1989',400),('1994-1997',400),('2010',400)]:
    path='city/'+('blanc_i_negre_' if '-' in yr else 'color_')+yr+'_'+str(pitch)+'.jpg'
    frame=crop(path,pitch,rect,factor)
    for j in range(x,r,10):
        for k in range(y,s,10):cv2.circle(frame,geo([j,k]),1,(106,80,174),1)
    cv2.putText(frame,yr,(10,24),0,.68,(30,226,245),2,16)
    vm.append(frame)
 out=Path('qa/poblet/prov.jpg')
 cv2.imwrite(str(out),np.vstack([np.hstack(vm[i:i+2]) for i in [0,2,4]]))
if __name__=='__main__':cross()

