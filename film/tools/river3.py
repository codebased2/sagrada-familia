import json, math, sys
LON0,LAT0=23.58951590869518,46.7699489442199
def P(lon,lat):
    return ((lon-LON0)*math.cos(math.radians((lat+LAT0)/2))*111319.49*math.cos(0)* (1/1) * (6378137*math.pi/180/111319.49), (lat-LAT0)*111132.95+ (lat-LAT0)**2*0)
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
A=(-539.,-705.); B=(1453.,-329.)
L=math.dist(A,B); ux=((B[0]-A[0])/L,(B[1]-A[1])/L)
def RW(p):
    dx,dy=p[0]-A[0],p[1]-A[1]; return (dx*ux[0]+dy*ux[1], -dx*ux[1]+dy*ux[0])
def walk(g):
    t=g['type'];c=g['coordinates']
    if t=='LineString':return [c]
    if t=='Polygon':return c
    if t=='MultiPolygon':return [q for p in c for q in p]
    if t=='MultiLineString':return c
    return []
src='/home/claude/src/Metropolitan/Cluj-Metropolitan/raw/wide.jsonl'
keep={}
for l in open(src):
    if 'w343499444' in l[:20] or 'r5232796' in l[:20] or 'w1337250262' in l[:20] or 'w596974681' in l[:20] or 'w491747179' in l[:20]:
        i,t,g=json.loads(l); keep[i]=(t,g)
t,g=keep['w343499444']; m=[MP(P(*p[:2])) for p in g['coordinates']]
print('downstream way: (k, x, y, s, t)')
for k,p in enumerate(m[:130]):
    s,tt=RW(p)
    if k%2==0: print(k, round(p[0]),round(p[1]),round(s),round(tt))
t,g=keep['r5232796']; print(t)
rings=walk(g); print('riverbank rings',len(rings))
out=[]
for r in rings:
    m=[MP(P(*p[:2])) for p in r]
    near=[p for p in m if -3200<p[0]<2600 and -2000<p[1]<1000]
    if near:
        xs=[p[0] for p in near]; ys=[p[1] for p in near]
        print(' ring n=%d near=%d x %.0f..%.0f y %.0f..%.0f'%(len(m),len(near),min(xs),max(xs),min(ys),max(ys)))
        out.append(m)
json.dump({'bank':out,'down':[MP(P(*p[:2])) for p in keep['w343499444'][1]['coordinates']][:200],'oxbow':[MP(P(*p[:2])) for p in walk(keep['w1337250262'][1])[0]],
  'becas':[MP(P(*p[:2])) for p in keep['w596974681'][1]['coordinates']], 'becas2':[MP(P(*p[:2])) for p in keep['w491747179'][1]['coordinates']]}, open('/home/claude/film/af_work/river_extra.json','w'))
print(keep['w1337250262'][0])
