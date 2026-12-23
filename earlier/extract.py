import json,math,sys
src=sys.argv[1]
LON0,LAT0=23.58951590869518,46.7699489442199
def P(lon,lat):
    return ((lon-LON0)*math.cos(math.radians((lat+LAT0)/2))*111319.49*math.cos(0)* (1/1) * (6378137*math.pi/180/111319.49), (lat-LAT0)*111132.95+ (lat-LAT0)**2*0)
def walk(g):
    t=g['type'];c=g['coordinates']
    if t=='Point':return [[c]]
    if t=='LineString':return [c]
    if t=='Polygon':return c[:1]
    if t=='MultiPolygon':return [p[0] for p in c]
    if t=='MultiLineString':return c
    return []
out=[]
for l in open(src):
    i,t,g=json.loads(l)
    rings=walk(g)
    if not rings:continue
    lon,lat=rings[0][0][:2]
    if not(23.655<lon<23.72 and 46.772<lat<46.80):continue
    if not any(k in t for k in('aeroway','building','waterway','highway','landuse','natural','barrier','man_made')):continue
    out.append({'id':i,'tags':t,'type':g['type'],'rings':[[P(*p[:2]) for p in r] for r in rings]})
json.dump(out,open('airport_osm.json','w'))
from collections import Counter
print(len(out),Counter((('aeroway='+o['tags']['aeroway']) if 'aeroway' in o['tags'] else next(k for k in('building','waterway','highway','landuse','natural','barrier','man_made') if k in o['tags'])) for o in out))
for o in out:
    t=o['tags']
    if t.get('aeroway') in('terminal','parking_position','runway','apron','gate','hangar','tower') or ('name' in t and 'building' in t):
        r=o['rings'][0]; xs=[p[0] for p in r]; ys=[p[1] for p in r]
        print(o['id'],t.get('aeroway'),t.get('building'),t.get('name'),t.get('ref'),o['type'],len(r),'x %.0f..%.0f y %.0f..%.0f'%(min(xs),max(xs),min(ys),max(ys)))
