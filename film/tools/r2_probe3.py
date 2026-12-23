import json, math, sys
exec(open('/home/claude/film/af_work/r2_probe.py').read().split("print(len(OSM))")[0])
W=(1453.,-329.); E=(-539.,-705.); L=math.dist(W,E); u=((E[0]-W[0])/L,(E[1]-W[1])/L); print('L',L,'u',u)
def sn(p): dx,dy=p[0]-W[0],p[1]-W[1]; return (round(dx*u[0]+dy*u[1],1), round(-dx*u[1]+dy*u[0],1))   # s along, n to the left(+ = north?)
def w(s,n=0): return (round(W[0]+u[0]*s-u[1]*n,1), round(W[1]+u[1]*s+u[0]*n,1))
print('east end 2040', w(2040), 'paved end', w(L+140), 'north test (n=+100)', w(1000,100))
for o in OSM:
    if o['tags'].get('ref') in ('G','F','K','I','A','H','B','C') and o['tags'].get('aeroway')=='taxiway': print(o['tags']['ref'], r(o), [sn(p) for p in r(o)])
SITE=json.load(open('/home/claude/film/site/airfield_site.json'))
print(SITE.keys())
east=[tuple(p) for p in SITE['river_east_old']]
prev=None
for p in east:
    q=sn(p)
    if prev and (prev[1]>0)!=(q[1]>0): print('river crosses centreline between', prev, q)
    prev=q
print('east river sn near end:', [sn(p) for p in east if abs(sn(p)[1])<120 and sn(p)[0]>1900])
# buildings near approach lines
for o in OSM:
    if 'building' in o['tags']:
        rr=r(o)
        for p in rr:
            s,n=sn(p)
            if abs(n)<28 and (2040<s<2990 or -620<s<0): print('building near approach', o['id'], o['tags'].get('building'), (s,n)); break
# roads crossing the approach lines
for o in OSM:
    h=o['tags'].get('highway')
    if h:
        rr=[sn(p) for p in r(o)]
        for a,b in zip(rr,rr[1:]):
            if (a[1]>0)!=(b[1]>0):
                t=a[1]/(a[1]-b[1]); s=a[0]+(b[0]-a[0])*t
                if 2040<s<3900 or -700<s<0: print('road crosses', o['id'], h, o['tags'].get('name'), round(s))
print('localiser', w(-249), 'GP', w(2040-316,-121), 'fire', sn((1,-779)), 'papi07', w(540,37.5), 'papi25', w(1740,-37.5))
print('G stop bar', sn((-181,-530)), 'FH', sn((1323,-192)))
for k in ('streams',):
    for s_ in SITE[k]:
        rr=[sn(tuple(p)) for p in s_]
        for a,b in zip(rr,rr[1:]):
            if (a[1]>0)!=(b[1]>0): print('stream crosses centreline at s', round(a[0]))
