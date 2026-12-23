"""Builds site/airfield_site.json for mod_airfield from the map pack (run with python3 -I; reads data only).
River and rail: (c) OpenStreetMap contributors, ODbL. Relief: elev.f32 of the Cluj-Metropolitan pack (its relief.py)."""
import json, math, sys
import numpy as np
PACK='/home/claude/src/Metropolitan/Cluj-Metropolitan'
LON0,LAT0=23.58951590869518,46.7699489442199
def P(lon,lat):
    return ((lon-LON0)*math.cos(math.radians((lat+LAT0)/2))*111319.49*math.cos(0)* (1/1) * (6378137*math.pi/180/111319.49), (lat-LAT0)*111132.95+ (lat-LAT0)**2*0)
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
def IMP(x,y):  # model -> world metres
    a=x; b=Y_WALL-y; return (_E[0]+a*_u[0]+b*_n[0], _E[1]+a*_u[1]+b*_n[1])
def dp(pts, tol):
    if len(pts)<3: return pts
    a,b=np.array(pts[0]),np.array(pts[-1]); d=b-a; L=np.hypot(*d) or 1
    dist=[abs((p[0]-a[0])*d[1]-(p[1]-a[1])*d[0])/L for p in pts]
    i=int(np.argmax(dist))
    if dist[i]<tol: return [pts[0],pts[-1]]
    return dp(pts[:i+1],tol)[:-1]+dp(pts[i:],tol)
R=lambda pts: [[round(p[0],1),round(p[1],1)] for p in pts]
up=None; down=None; rails=[]; streams=[]
for l in open(PACK+'/raw/somes.jsonl'):
    i,t,g=json.loads(l)
    if i=='w350017843': up=[MP(P(*p[:2])) for p in g['coordinates']]
for l in open(PACK+'/raw/wide.jsonl'):
    h=l[:14]
    if 'w343499444' in h:
        i,t,g=json.loads(l); down=[MP(P(*p[:2])) for p in g['coordinates']]
    elif '"railway"' in l:
        i,t,g=json.loads(l)
        if t.get('railway')=='rail' and t.get('name')=='300' and g['type']=='LineString':
            m=[MP(P(*p[:2])) for p in g['coordinates']]
            if any(-4600<p[0]<3600 and -2500<p[1]<1500 for p in m) and math.dist(m[0],m[-1])>200: rails.append(R(dp(m,1.5)))
    elif '"waterway"' in l:
        i,t,g=json.loads(l)
        if t.get('waterway')=='stream' and g['type']=='LineString' and t.get('tunnel')!='culvert':
            m=[MP(P(*p[:2])) for p in g['coordinates']]
            if any(-4600<p[0]<3600 and -1500<p[1]<1500 for p in m): streams.append(R(dp([p for p in m if -5000<p[0]<4200 and -2600<p[1]<2600],3)))
# index of the regularised reach in the upstream way
iW=min(range(len(up)), key=lambda k: math.dist(up[k],(1105,-724))); iE=min(range(len(up)), key=lambda k: math.dist(up[k],(-410,-925)))
print('west junction node',iW,up[iW],'east junction node',iE,up[iE])
jd=min(range(len(down)), key=lambda k: math.dist(down[k],(-3536,-1842)))
upstream=[p for p in up[:iW+1] if p[0]<5300]
nat_east=up[iE:]+down[1:jd+1]
downstream=[p for p in down[jd:] if p[0]>-6600 and p[1]>-5400]
out=dict(
  river_upstream=R(dp(upstream,2.5)),                 # static, west of the regularised reach (flows toward -x)
  river_west_new=R(up[iW:iE+1]),                      # regularised reach as mapped (straight, parallel to runway 07/25)
  river_east_old=R(dp(nat_east,2.0)),                 # natural course round the runway end, to the downstream junction
  river_downstream=R(dp(downstream,3.0)),
  rails=rails, streams=[s for s in streams if len(s)>1])
# ---- relief on a model-frame grid, metres above the airfield (315.2 m)
m=2.93219971; base=345.0870361328
el=np.fromfile(PACK+'/film/map/elev.f32','<f4').reshape(1025,2049)*m+base-315.2
X0,X1,Y0,Y1,ST=-6600,5800,-5400,5000,100
xs=np.arange(X0,X1+1,ST); ys=np.arange(Y0,Y1+1,ST); H=np.zeros((len(ys),len(xs)))
def samp(e,n):
    a=e/(4*m)+1024; b=n/(4*m)+512
    out_=max(0,-a, a-2048, -b, b-1024)*4*m
    a=min(max(a,0),2047.999); b=min(max(b,0),1023.999); i,j=int(a),int(b); fa,fb=a-i,b-j
    v=(el[j,i]*(1-fa)+el[j,i+1]*fa)*(1-fb)+(el[j+1,i]*(1-fa)+el[j+1,i+1]*fa)*fb
    return v,out_
for j,y in enumerate(ys):
    for i,x in enumerate(xs):
        e,n=IMP(x,y); v,o=samp(e,n)
        # average a 3x3 neighbourhood (60 m) to drop building noise
        vv=[samp(e+dx,n+dy)[0] for dx in (-60,0,60) for dy in (-60,0,60)]; v=sum(vv)/9
        H[j,i]=v+(o*.035+18*math.sin(x*.0021+y*.0013)*min(1,o/600) if o>0 else 0)
print('relief range',H.min(),H.max(),'at terminal',H[int((0-Y0)/ST),int((0-X0)/ST)])
for name,pts in (('runway',[(-539,-705),(1453,-329)]),('river east old',out['river_east_old'][::6]),('channel',[(-422,-934),(-2676,-1370),(-3490,-1820)])):
    hs=[]
    for (x,y) in pts: hs.append(round(float(samp(*IMP(x,y))[0]),1))
    print(name,hs[:40])
out['relief']=dict(x0=X0,y0=Y0,step=ST,nx=len(xs),ny=len(ys),h=[round(float(v),1) for v in H.ravel()])
json.dump(out,open('/home/claude/film/site/airfield_site.json','w'),separators=(',',':'))
for k,v in out.items(): print(k, len(v) if not isinstance(v,dict) else 'grid')
