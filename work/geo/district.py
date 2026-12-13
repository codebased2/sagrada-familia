from pathlib import Path
import numpy as np,cv2,json
root=Path('qa/carrer')
fs=json.load(open('city/parts.json'))['parts']
early=json.load(open('city/earlier.json'))
def proj(p):
    return np.rint(np.asarray(p)*[3.,-3.]+[645.,315.]).astype('i')
def view(year):
    im=np.zeros((630,1290,3),'B')
    im[:]=[41,57,52]
    def draw(p,col):
        x,y=np.array(p).mean(0)
        if abs(x)>239 or abs(y)>128:return
        v=proj(p)
        cv2.fillPoly(im,[v],col)
        cv2.polylines(im,[v],True,(46,44,41),1,16)
    for _,t,n,p in fs:
        if t>year: continue
        draw(p,[(128,157,174),(128,181,199),(96,161,211),(77,148,230)][min(3,n//2)])
    for _,a,b,n,p,x,y in early:
        if a<=year<b:draw(p,(134,173,114))
    for x in range(-200,201,20):cv2.putText(im,str(x),(645+x*3-14,26),0,.384,(248,219,214))
    for y in range(-100,101,20):cv2.putText(im,str(y),(3,315-y*3),0,.384,(248,219,214))
    for z in [-73.3,75.8,-66.55,66.55]:cv2.line(im,proj((z,130)),proj((z,-130)),(210,200,133)if abs(z)>70 else (127,125,125))
    for z in [-66.56,62,-74.55,58.55]:cv2.line(im,proj((-258,z)),proj((230,z)),(210,200,133)if z in [-66.56,62] else (127,125,125))
    for k in range(-10,11):
        for j in range(-5,6):
            cv2.circle(im,proj((20*k,20*j)),2,(162,171,183),1)
    cv2.imwrite(str(root/('lots%d.jpg'%year)),im)
for y in [1895,1910,1933,1957,1977,2026]:view(y)

