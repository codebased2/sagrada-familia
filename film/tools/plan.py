import json, math, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
OSM = json.load(open('/home/claude/film/site/airport_osm.json'))
_E = (7706., 1476.); _u = (-126/127.14, -17/127.14); _n = (-.1337, .9910); Y_WALL=8.8
def MP(p):
    dx, dy = p[0]-_E[0], p[1]-_E[1]; return (dx*_u[0]+dy*_u[1], Y_WALL-(dx*_n[0]+dy*_n[1]))
ex=json.load(open('af_work/river_extra.json')); riv=json.load(open('af_work/river_model.json'))
xl=[float(v) for v in sys.argv[2:6]] if len(sys.argv)>5 else [-3600,2700,-1700,1100]
fig=plt.figure(figsize=(16,16*(xl[3]-xl[2])/(xl[1]-xl[0])+.3),dpi=100); ax=plt.gca()
for o in OSM:
    t=o['tags']; 
    for r in o['rings']:
        m=[MP(p) for p in r]; xs=[p[0] for p in m]; ys=[p[1] for p in m]
        if 'building' in t: ax.fill(xs,ys,color='#999',lw=0)
        elif t.get('aeroway')=='runway': ax.plot(xs,ys,color='k',lw=3)
        elif t.get('aeroway')=='stopway': ax.plot(xs,ys,color='r',lw=3)
        elif t.get('aeroway')=='taxiway': ax.plot(xs,ys,color='#c80',lw=1.2); 
        elif t.get('aeroway')=='apron': ax.fill(xs,ys,color='#fd8',lw=0,alpha=.6)
        elif t.get('aeroway')=='aerodrome': ax.plot(xs,ys,color='m',lw=.8,ls='--')
        elif t.get('aeroway')=='parking_position' and len(m)<=3: ax.plot(xs,ys,color='g',lw=1); ax.text(xs[-1],ys[-1],t.get('ref',''),fontsize=6,color='g')
        elif 'highway' in t:
            hw=t['highway']; ax.plot(xs,ys,color={'trunk':'#e33','primary':'#e33','secondary':'#e83','proposed':'#aaf'}.get(hw,'#ccc'),lw={'trunk':1.5,'primary':1.5,'secondary':1.2}.get(hw,.4))
        elif 'waterway' in t: ax.plot(xs,ys,color='b',lw=1)
        elif t.get('natural')=='water': ax.fill(xs,ys,color='#6cf',lw=0)
        elif t.get("natural") in ("wetland","grassland") or t.get("landuse") in ("meadow","grass","forest"): ax.fill(xs,ys,color={"wetland":"#9d9","grassland":"#dfc","meadow":"#dfc","grass":"#efd","forest":"#7b7"}[t.get("natural") or t.get("landuse")],lw=0,alpha=.7)
        elif t.get("landuse") in("construction","military","industrial","farmland"): ax.plot(xs,ys,color={'construction':'orange','military':'olive','industrial':'#b9b','farmland':'#cc8'}[t['landuse']],lw=.6)
        elif 'barrier' in t: ax.plot(xs,ys,color='#555',lw=.5,ls=':')
    if t.get('aeroway')=='taxiway' and t.get('ref'):
        m=[MP(p) for p in o['rings'][0]]; ax.text(m[len(m)//2][0],m[len(m)//2][1],t['ref'],fontsize=7,color='#850')
for r in ex['bank']: ax.fill([p[0] for p in r],[p[1] for p in r],color='#39f',alpha=.5,lw=0)
ax.plot([p[0] for p in riv],[p[1] for p in riv],color='b',lw=1); ax.plot([p[0] for p in ex['down']],[p[1] for p in ex['down']],color='b',lw=1)
ax.plot([p[0] for p in ex['becas']+[]],[p[1] for p in ex['becas']],color='c',lw=1); ax.plot([p[0] for p in ex['becas2']],[p[1] for p in ex['becas2']],color='c',lw=1)
ax.set_xlim(xl[1],xl[0]); ax.set_ylim(xl[3],xl[2]); ax.set_aspect('equal'); ax.grid(True,lw=.3); 
step=100 if xl[1]-xl[0]<1500 else 500
import numpy as np
ax.set_xticks(np.arange(math.ceil(xl[0]/step)*step,xl[1],step)); ax.set_yticks(np.arange(math.ceil(xl[2]/step)*step,xl[3],step)); ax.tick_params(labelsize=6)
plt.tight_layout(); plt.savefig(sys.argv[1])
