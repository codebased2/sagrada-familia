import json, math, sys
LON0,LAT0=23.58951590869518,46.7699489442199
def P(lon,lat):
    return ((lon-LON0)*math.cos(math.radians((lat+LAT0)/2))*111319.49*math.cos(0)* (1/1) * (6378137*math.pi/180/111319.49), (lat-LAT0)*111132.95+ (lat-LAT0)**2*0)
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
def walk(g):
    t=g['type'];c=g['coordinates']
    if t=='Point':return [[c]]
    if t=='LineString':return [c]
    if t=='Polygon':return c[:1]
    if t=='MultiPolygon':return [p[0] for p in c]
    if t=='MultiLineString':return c
    return []
for fn in sys.argv[1:]:
    n=0
    for l in open(fn):
        n+=1
        i,t,g=json.loads(l)
        if not ('waterway' in t or t.get('natural')=='water' or 'railway' in t and t.get('railway')=='rail'): continue
        for r in walk(g):
            m=[MP(P(*p[:2])) for p in r]
            if not any(-4500<p[0]<3500 and -3000<p[1]<2500 for p in m): continue
            xs=[p[0] for p in m]; ys=[p[1] for p in m]
            L=sum(math.dist(a,b) for a,b in zip(m,m[1:]))
            print(fn.split('/')[-1], i, g['type'], len(m), {k:v for k,v in t.items() if k in('waterway','name','natural','water','railway','tunnel','intermittent','width','construction','proposed','start_date','note','description','fixme')}, 'x %.0f..%.0f y %.0f..%.0f L %.0f'%(min(xs),max(xs),min(ys),max(ys),L))
    print(fn, n, 'lines')
