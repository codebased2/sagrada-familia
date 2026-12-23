import json, math, sys
sys.path.insert(0,'/home/claude/film/af_work')
LON0,LAT0=23.58951590869518,46.7699489442199
def P(lon,lat):
    return ((lon-LON0)*math.cos(math.radians((lat+LAT0)/2))*111319.49*math.cos(0)* (1/1) * (6378137*math.pi/180/111319.49), (lat-LAT0)*111132.95+ (lat-LAT0)**2*0)
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
A=(-539.,-705.); B=(1453.,-329.)   # runway ends (east, west) -- refine below
L=math.dist(A,B); ux=((B[0]-A[0])/L,(B[1]-A[1])/L)
def RW(p):  # along from east threshold toward west (s), lateral t (+ = south)
    dx,dy=p[0]-A[0],p[1]-A[1]; return (dx*ux[0]+dy*ux[1], -dx*ux[1]+dy*ux[0])
print('runway L',L,'dir',ux)
src='/home/claude/src/Metropolitan/Cluj-Metropolitan/raw/somes.jsonl'
for l in open(src):
    i,t,g=json.loads(l)
    r=g['coordinates']
    m=[MP(P(*p[:2])) for p in r]
    print(i,t,len(m),'first',m[0],'last',m[-1])
    out=[]
    for k,p in enumerate(m):
        if -2600<p[0]<2600:
            s,tt=RW(p); out.append((k,round(p[0]),round(p[1]),round(s),round(tt), r[k][0], r[k][1]))
    for o in out: print(o)
    json.dump([m[k] for k in range(len(m)) if -3200<m[k][0]<3000], open('/home/claude/film/af_work/river_model.json','w'))
