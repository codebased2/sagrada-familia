"""Plan of what mod_airfield places, in the model frame, with the suggested camera views. No render."""
import sys; sys.path[:0]=['/home/claude/film','/home/claude/film/modules']
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import lib
from lib import *
import mod_airfield as m
fig=plt.figure(figsize=(18,8.2),dpi=100); ax=plt.gca(); P=lambda pts,**k: ax.plot([p[0] for p in pts],[p[1] for p in pts],**k)
for o in OSM:
    r=[MP(p) for p in o['rings'][0]]
    if 'building' in o['tags']: ax.fill([p[0] for p in r],[p[1] for p in r],color='#bbb',lw=0)
    elif tagv(o,'aeroway')=='taxiway': P(r,color='#c80',lw=.8)
    elif tagv(o,'highway') in('trunk','primary','secondary'): P(r,color='#e99',lw=.8)
for k,c in (('river_upstream','#27f'),('river_downstream','#27f'),('river_east_old','#07a')): P(m.SITE[k],color=c,lw=2)
P(m.smooth_line(m.OLD_WEST),color='#07a',lw=2,ls='--'); P(m.smooth_line(m.OLD_BECAS,30),color='#5bd',lw=1,ls=':')
P(m.CH_W1,color='c',lw=3); P(m.CH_E,color='m',lw=3)
for pts,c in ((m.FIELD,'#9c9'),(m.APRON_65,'#a60'),(m.APRON_05,'#d90'),(m.APRON_1E,'#fb0'),(m.APRON_2W,'#fb0'),(m.APRON_2E,'#f80'),(m.PAD_E,'#d90')): P(pts+[pts[0]],color=c,lw=1.2)
rw=m.Leg(m.RW_W,m.RW_E); old=m.Leg(m.OLD_E,(m.OLD_E[0]+m.OLD_DIR[0]*m.OLD_FULL,m.OLD_E[1]+m.OLD_DIR[1]*m.OLD_FULL))
P([m.RW_W,m.RW_E],color='k',lw=4); P([m.RW_E,rw.w(rw.L+m.STOP_E)],color='r',lw=4); P([m.RW_E,rw.w(rw.L+m.EXT_LEN-m.RWY_LEN)],color='k',lw=2,ls='--')
P([old.w(0),old.w(m.OLD_FULL)],color='#555',lw=3); P([old.w(m.OLD_65[0]),old.w(m.OLD_65[1])],color='#222',lw=1,ls=':')
for k,(a,b) in m.STAND.items(): P([a,b],color='g',lw=1); ax.text(b[0],b[1],k,fontsize=6,color='g')
P(m.BUS_DOORS+m.BUS_ROAD+m.BUS_SPINE,color='b',lw=1.2,ls='-.'); P(m.BUS_ROAD[:5]+m.BUS_EAST,color='b',lw=1.2,ls='-.')
for (x,y),t,_ in m.MASTS: ax.plot(x,y,'*',color='orange',ms=7)
ax.plot(*m.BRIDGE,'s',color='m',ms=6)
for i,v in enumerate(open('/home/claude/film/af_work/views.txt').read().split()):
    x,y,z,tx,ty,tz,l=[float(q) for q in v.split(',')]; ax.annotate('',xy=(x+(tx-x)*.35,y+(ty-y)*.35),xytext=(x,y),arrowprops=dict(arrowstyle='->',color='purple',lw=1)); ax.text(x,y,str(i+1),color='purple',fontsize=9,weight='bold')
ax.set_xlim(1900,-3700); ax.set_ylim(520,-1950); ax.set_aspect('equal'); ax.grid(True,lw=.3); ax.tick_params(labelsize=7)
ax.set_title('mod_airfield plan, model frame (x west, y south). black: runway 07/25, red: stopway, dashed black: forecast extension, grey: old runway 08/26 (estimate), cyan: west reach, magenta: new channel,\nblue: river (dashed: pre-2012 bed, estimate), green: stand lines used, blue dash-dot: bus route, stars: floodlight masts, purple: suggested views. Map (c) OpenStreetMap contributors',fontsize=8)
plt.tight_layout(); plt.savefig('/home/claude/film/tests/af_plan.png')
