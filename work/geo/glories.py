import urllib.parse,urllib.request
from pathlib import Path
import cv2
import numpy as np
root=Path("qa/poblet")
def ortho(year):
 name='ortofoto_blanc_i_negre_'+year
 f=root/('glories-'+year+'.jpg')
 base='https://geoserveis.icgc.cat/servei/catalunya/orto-territorial/wms?'
 q={'SERVICE':'WMS','VERSION':'1.3.0','REQUEST':'GetMap','LAYERS':name,'CRS':'EPSG:25831','BBOX':'431058,4582760,433358,4585060','WIDTH':3220,'HEIGHT':3220,'STYLES':'','FORMAT':'image/jpeg'}
 u=base+urllib.parse.urlencode(q)
 if not f.exists():
    req=urllib.request.Request(u,headers={'User-Agent':'CasaDeLlum/1.0'})
    b=urllib.request.urlopen(req,timeout=45).read()
    assert b[:2]==bytes([255,216]),b[:100]
    f.write_bytes(b)
    with (root/'city-register.tsv').open("a") as fp:print(f,u,sep='\t',file=fp)
 return cv2.imread(str(f))
if __name__=='__main__':
 for y in ['1970-1977','1956-1957','1983-1989']:
    im=ortho(y)
    print(y,im.shape,flush=True)
def remap(yr,L=360,B=-1550,R=1620,T=-290,d=1):
    im=ortho(yr)
    yy,xx=np.mgrid[T:B:-1./d,L:R:1./d].astype('f')
    a=(430986.52174577-431058+xx*.72537437-yy*.68835458)*1.4
    b=(4585060-4583889.73004854-xx*.68835458-yy*.72537437)*1.4
    return cv2.remap(im,a,b,cv2.INTER_CUBIC)
def grid(yr,L=200,B=-1900,R=1900,T=-200,d=.58):
    import json
    mp=remap(yr,L,B,R,T,d)
    tag=np.zeros_like(mp)
    for i,y,n,p in json.load(open("city/parts.json"))['parts']:
        if y<=(1977 if yr!='1956-1957' else 1957):
            q=np.rint((np.asarray(p)-[L,T])*[d,-d]).astype('i')
            cv2.fillPoly(tag,[q],(56,172,35))
    map=cv2.addWeighted(mp,.91,tag,.41,.0)
    for x in range(L,R,100):
        u=round((x-L)*d);cv2.putText(map,str(x),(u+1,13),0,.34,(35,195,228),1,16)
        for y in range(T,B,-100):
            v=round((T-y)*d);cv2.circle(map,(u,v),2,(30,70,182),-1)
            if x==L:cv2.putText(map,str(y),(1,v-3),0,.34,(35,195,228),1,16)
    cv2.imwrite(str(root/('glmap-'+yr+'.jpg')),map)
