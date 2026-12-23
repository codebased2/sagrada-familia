import json, math, sys
from collections import Counter
OSM = json.load(open('/home/claude/film/site/airport_osm.json'))
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
print(len(OSM))
c = Counter()
for o in OSM:
    t=o['tags']
    for k in ('aeroway','waterway','highway','railway','landuse','natural','building','barrier','man_made'):
        if k in t: c[(k,t[k])]+=1; break
for k,v in sorted(c.items()): print(k,v)
print('--- aeroway & waterway')
for o in OSM:
    t=o['tags']
    if 'aeroway' in t or 'waterway' in t or t.get('natural')=='water' or 'railway' in t:
        r=[MP(p) for p in o['rings'][0]]; xs=[p[0] for p in r]; ys=[p[1] for p in r]
        L=sum(math.dist(a,b) for a,b in zip(r,r[1:]))
        print(o['id'],o['type'],len(r),{k:v for k,v in t.items() if k in('aeroway','waterway','name','ref','surface','natural','water','width','length','railway','tunnel','intermittent')},'x %.0f..%.0f y %.0f..%.0f L %.0f'%(min(xs),max(xs),min(ys),max(ys),L), 'first (%.0f,%.0f) last (%.0f,%.0f)'%(r[0]+r[-1]))
