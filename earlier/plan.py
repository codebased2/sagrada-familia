import json,math,sys
from PIL import Image,ImageDraw
d=json.load(open('airport_osm.json'))
E=(7706.,1476.); ux,uy=(-126/127.14,-17/127.14); nx,ny=(-uy*-1, ux*-1)  # n = north-pointing
nx,ny=(-0.1337,0.9910)
YW=8.8
def M(p): 
    dx,dy=p[0]-E[0],p[1]-E[1]; return (dx*ux+dy*uy, YW-(dx*nx+dy*ny))
S=2.0; W,H=1500,1100; ox,oy=420,520
def px(p): x,y=M(p); return (W-(ox+x*S), oy+y*S)   # west to the left, north up
im=Image.new('RGB',(W,H),(60,84,52)); dr=ImageDraw.Draw(im)
def tag(o,k): return o['tags'].get(k)
for o in d:
    if tag(o,'aeroway')=='apron': dr.polygon([px(p) for p in o['rings'][0]],fill=(150,150,146))
for o in d:
    a=tag(o,'aeroway'); r=o['rings'][0]
    if a=='taxiway': dr.line([px(p) for p in r],fill=(120,120,118),width=int(18*S)); 
    if a=='runway': dr.line([px(p) for p in r],fill=(70,70,72),width=int(45*S))
for o in d:
    a=tag(o,'aeroway'); r=o['rings'][0]
    if a=='taxiway': dr.line([px(p) for p in r],fill=(230,200,40),width=1)
    if 'building' in o['tags']: dr.polygon([px(p) for p in r],fill=(200,170,120) if a=='terminal' else (110,100,95),outline=(20,20,20))
    if a=='parking_position':
        if len(r)>=5: dr.line([px(p) for p in r],fill=(200,60,50),width=1)
        else:
            dr.line([px(p) for p in r],fill=(255,230,0),width=3); q=px(r[-1]); dr.ellipse([q[0]-4,q[1]-4,q[0]+4,q[1]+4],fill=(255,0,0)); dr.text((q[0]+6,q[1]-6),str(tag(o,'ref')),fill=(255,255,255))
            if tag(o,'ref') in('4','5','6','23'): print('stand',tag(o,'ref'),[tuple(round(v,1) for v in M(p)) for p in r])
    if tag(o,'highway')=='service' and all(-80<M(p)[0]<330 and -220<M(p)[1]<20 for p in r): dr.line([px(p) for p in r],fill=(245,245,245),width=2)
# model facade
dr.line([ (W-(ox+0*S),oy),(W-(ox+143*S),oy)],fill=(255,210,0),width=4)
dr.text((20,20),'N up, model frame. yellow bar = arch column line (x=0 east .. 143 west)',fill=(255,255,255))
im.save('plan.png')
for o in d:
    if tag(o,'aeroway')=='apron' and tag(o,'ref')=='1': print('apron1',[tuple(round(v) for v in M(p)) for p in o['rings'][0]])
    if tag(o,'aeroway')=='runway': print('rwy',tag(o,'ref'),[tuple(round(v) for v in M(p)) for p in o['rings'][0]])
