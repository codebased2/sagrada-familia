import json, math
OSM = json.load(open('/home/claude/film/site/airport_osm.json'))
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
for o in OSM:
    t=o['tags']
    if t.get('aeroway') in ('taxiway','runway','stopway','apron') :
        m=[MP(p) for p in o['rings'][0]]
        if t.get('ref') in ('D','H','F','G','E','I','07/25','25','1','2','B','C','A','K') or t.get('aeroway')!='taxiway':
            print(o['id'],t.get('aeroway'),t.get('ref'),t.get('name'),{k:v for k,v in t.items() if k not in('aeroway','ref','name')})
            print('   ',' '.join('(%.0f,%.0f)'%p for p in m))
for o in OSM:
    t=o['tags']
    if t.get('landuse') in ('construction','military') or t.get('aeroway')=='aerodrome':
        m=[MP(p) for p in o['rings'][0]]
        print(o['id'],t); print('   ',' '.join('(%.0f,%.0f)'%p for p in m))
