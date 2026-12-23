import json, math, sys
sys.path.insert(0,'/home/claude/film')
HERE='/home/claude/film'
OSM=json.load(open(HERE+'/site/airport_osm.json'))
Y_FRAME=8.8
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910)
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_FRAME-(dx*_n[0]+dy*_n[1]))
def r(o): return [tuple(round(v,1) for v in MP(p)) for p in o['rings'][0]]
print(len(OSM))
import collections
c=collections.Counter()
for o in OSM:
    t=o['tags']
    for k in ('aeroway','highway','building','waterway','man_made','barrier','footway','crossing'):
        if k in t: c[(k,t[k])]+=1
print(c)
print('--- taxiways')
for o in OSM:
    if o['tags'].get('aeroway')=='taxiway':
        rr=r(o); L=sum(math.dist(a,b) for a,b in zip(rr,rr[1:]))
        print(o['id'], o['tags'].get('ref'), o['tags'].get('width'), round(L), rr[0], rr[-1], len(rr))
print('--- parking positions')
for o in OSM:
    if o['tags'].get('aeroway')=='parking_position':
        print(o['id'], o['type'], o['tags'].get('ref'), r(o))
print('--- aprons, runway, other aeroway')
for o in OSM:
    a=o['tags'].get('aeroway')
    if a and a not in ('taxiway','parking_position'):
        rr=r(o); print(o['id'], a, o['tags'].get('ref'), o['tags'].get('name'), len(rr), rr[:3], {k:v for k,v in o['tags'].items() if k not in('aeroway',)})
