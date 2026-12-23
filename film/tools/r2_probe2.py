import json, math, sys
exec(open('/home/claude/film/af_work/r2_probe.py').read().split("print(len(OSM))")[0])
def inbox(rr,x0,x1,y0,y1): return any(x0<p[0]<x1 and y0<p[1]<y1 for p in rr)
print('--- service/foot ways airside')
for o in OSM:
    t=o['tags']; h=t.get('highway')
    if h in ('service','footway','pedestrian','path','steps','track') :
        rr=r(o)
        if inbox(rr,-720,440,-460,30):
            print(o['id'],h,{k:v for k,v in t.items() if k!='highway'},rr)
print('--- buildings airside / fire / tanks / other odd')
for o in OSM:
    t=o['tags']
    if t.get('building') in('fire_station','hangar') or 'man_made' in t or t.get('aeroway') in('hangar',) or 'start_date' in t:
        rr=r(o); cx=sum(p[0] for p in rr)/len(rr); cy=sum(p[1] for p in rr)/len(rr)
        if abs(cx)<2600 and abs(cy)<1500: print(o['id'],o['type'],t,(round(cx),round(cy)),rr[:6])
print('--- barrier')
for o in OSM:
    t=o['tags']
    if 'barrier' in t:
        rr=r(o)
        if inbox(rr,-720,440,-460,60): print(o['id'],t,rr)
