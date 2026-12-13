"""Unfinished tenements appear at street scale as the Eixample is infilled.
Every in-progress wall follows the same cadastral ring as its finished volume.
The a priori dates are year intervals, interpolated across several exposures."""
from assembly import *
from collections import defaultdict
from math import dist
from random import Random
def schedule(era,key,r,a):
    if a<=1 or a>=1441 or r>=311.:return a,a
    if era=='early' and str(key)=='1140701DF3814A':return 652,669
    if era=='late' and str(key)=='1041225DF3814A':return 723,738
    source=Random('replà'+str(key))
    to=526 if era=='historic' else 703 if era=='early' else 1241
    start=270 if era=='historic' else 575 if era=='early' else 704
    if not start<=a<=to:return a,a
    begin=a-source.randrange(2,5)+source.choice([0,0,1,1,2,3])
    if era=="historic" and begin>496:begin=496+round((begin-496)*.417)+source.choice([-2,-1,0])
    finish=min(to if era!="historic" else 512,begin+source.choice([4,5,5,6,6,7]))
    return min(begin,finish-2),finish

class Neighbours:
    def __init__(self,era):
        self.jobs=defaultdict(Geo);self.era=era
    def scaffold(self,key,r,ring,x,y,base,h,n,a,wall):
        arrival,ready=schedule(self.era,key,r,a)
        if ready<=arrival:return
        if max(dist(i,j) for i,j in zip(ring,ring[1:]+ring[:1]))<2.1:return
        area=.5*abs(sum(u*q-v*p for (u,v),(p,q) in zip(ring,ring[1:]+ring[:1])))
        if area<11:return
        here=(self.era=='early' and str(key)=='1140701DF3814A') or (self.era=='late' and str(key)=='1041225DF3814A')
        rng=Random(str(key)+' bastida')
        count=min(ready-arrival,max(2,n+1));dur=ready-arrival
        brick=rng.choice(['9a6855','9e775c','995e45','b27959','a5846c'])
        band=rng.choice(['918174','a28467','b8997d','967566'])
        plank=rng.choice(['6f5e47','655544','7a634e','87684f'])
        shade=rng.choice(['49433a','3c3634','433830','323538','574336'])
        for phase in range(count):
            af=arrival+round(phase*dur/count)
            bf=arrival+round((phase+1)*dur/count)
            g=self.jobs[af,bf]
            top=base+h*(phase+.55)/(count-.19)
            floors=int((top-base)*n/h)
            dz=h/n;zfull=base+floors*dz
            if floors:
                g.panel([(u,v,zfull-.061) for u,v in ring],band)
            for i,((u,v),(p,q)) in enumerate(zip(ring,ring[1:]+ring[:1])):
                length=hypot(p-u,q-v)
                if length<.24:continue
                angle=atan2(q-v,p-u)
                outward=sin(angle)*(x-u)-cos(angle)*(y-v)
                sign=-1 if outward<=0 else 1
                g.frame((u,v,base),angle)
                tall=max(zfull+.03,top-(.03 if i%2==0 else .42))
                aheight=tall-base
                m=wall if phase>=count-2 and i%3 else brick
                dx=max(1,round(length/3.275));pitch=length/dx
                if r<240 and floors and length>3.35:
                    # Material brought up to be worked on this course, inboard of the parapet.
                    if i%3!=1:
                        x2=length*(.318+.071*(i%4))
                        for row in range(2):
                            for w in range(3+(i+phase)%3):
                                g.box((x2+.031*sin(w+i+row),-sign*(.564+row*.274),floors*dz-.023+w*.081),(min(3.2,.439*length),.259,.081),plank)
                    if i%2==1:
                        for j in range(2):
                            g.box((length*.772,-sign*(.74+j*.56),floors*dz+.115),(.88,.544,.348),brick)
                        g.box((length*.772,-sign*.993,floors*dz+.384),(.72,.915,.193),band)
                # Render the built floors with dark, as yet unglazed, reveals.
                if floors:
                    finish=signed_floor(phase,count,n) if here else 0
                    bot=finish*dz if finish>0 else -.81
                    g.panel([(0,0,bot),(length,0,bot),(length,0,floors*dz),(0,0,floors*dz)],m)
                    if length>1.73:
                        for k in range(finish,floors):
                            for j in range(dx):
                                x0=(j+.298)*pitch;x1=(j+.678)*pitch
                                z0=(k+.125)*dz;z1=(k+.784)*dz
                                g.panel([(x0,.044*sign,z0),(x1,.044*sign,z0),(x1,.044*sign,z1),(x0,.044*sign,z1)],shade)
                            g.box((length*.5,0,(k+1)*dz-.068),(length,.271,.14),band)
                # An unfinished upper floor with real see-through window reveals,
                # single brick piers, corner returns and an uneven course.
                zbot=floors*dz if floors else -.427
                for j in range(dx):
                    top1=max(zbot+.02,aheight-abs(.271*sin(3.31*j+i)))
                    cut=top1-zbot
                    for b in (.149,.841):
                        g.box(((j+b)*pitch,0,zbot+cut*.5),(pitch*.311,.302,cut),brick)
                    g.box(((j+.5)*pitch,0,zbot+min(.238,cut*.49)),(pitch*.407,.29,min(.476,cut)),brick)
                if r<238 and length>5.1 and (u-x)*x+(v-y)*y<0 and i%2==0:
                    nf=max(2,round(length/3.652))
                    for k in range(nf+1):
                        xj=k*length/nf
                        g.rod((xj,1.27*sign,-.356),(xj+.052,1.27*sign,aheight+1.67),.078,plank,5)
                        g.rod((xj,1.32*sign,aheight-.522),(xj,.116*sign,aheight-.522),.072,plank,5)
                        if k%2==0 and k<nf:
                            g.rod((xj,1.25*sign,aheight+.117),(xj+length/nf,1.25*sign,max(0.,aheight-3.78)),.071,plank,5)
                    g.box((length*.5,.733*sign,aheight-.428),(length+.253,1.082,.091),plank)
                    g.box((length*.5,1.208*sign,aheight+.729),(length+.318,.117,.117),plank)
                g.frame()
    def finish(self,cat):
        for (a,b),g in self.jobs.items():
            if g.f:g.make('Cases en construcció  •  %04d'%a,cat,a,b)
        note('Construction stages on nearby plots',len(self.jobs))
def signed_floor(phase,count,n):
    # Lower storeys have already acquired their finish as the upper
    # structure is being built. Permit intervals are approximate.
    return min(n,max(0,int(n*(phase+.55)/(count-.19))-1))
def glazing(cat,g,base,h,n,r,key,era,ar):
    """Clip the final dressed elevation one floor at a time. Protect all
    UVs along new edges, including those in adjoining sections of a lot."""
    start,ready=schedule(era,key,r,ar)
    count=min(ready-start,max(2,n+1))
    if count<2 or n<2:
        g.make('Solar de Mallorca' if key=='1140701DF3814A' else 'Solar de Provença',cat,ready)
        return
    dz=h/n
    floor=[Geo() for _ in range(n+1)]
    mlist=list(g.mi.keys())
    def clipped(points,z,k):
        out=[]
        for i,q in enumerate(points):
            p=points[i-1]
            if ((p[2]-z)*k<0)!=((q[2]-z)*k<0):
                d=(z-p[2])/(q[2]-p[2])
                out.append(tuple(b+d*(e-b) for b,e in zip(p,q)))
            if (q[2]-z)*k>=0:out.append(q)
        return out
    for i,face in enumerate(g.f):
        mat0=mlist[g.ms[i]]
        points=[tuple(g.v[k]) for k in face]
        prev=[v[2] for v in points]
        if i in g.uv:points=[v+tuple(w) for v,w in zip(points,g.uv[i])]
        lo=max(0,min(n,int((min(prev)-base)/dz)))
        hi=max(0,min(n,int((max(prev)-base)/dz)))
        for k in range(lo,hi+1):
            p=points
            if k>lo:p=clipped(p,base+dz*k,1)
            if k<hi:p=clipped(p,base+dz*(k+1),-1)
            if len(p)>=3:
                floor[k].panel([v[:3] for v in p],mat0,[v[3:] for v in p] if i in g.uv else None,g.sm[i])
    for i,q in enumerate(floor):
        if not q.f:continue
        k=next((j for j in range(count) if signed_floor(j,count,n)>i),count)
        begin=start+round(k*(ready-start)/count)
        q.make(('Mallorca' if key=='1140701DF3814A' else 'Provença')+' • tancament, pis '+str(i+1),cat,begin)
    if n>=6 and key=='1140701DF3814A':
        # Temporary decks are removed from each floor on completion.
        for j in range(n):
            deck=Geo()
            t=start+round((j+1)*(ready-start)/(n+1))
            y=-79.176
            for k in range(16):
                x=-14.687+2.201*k
                z=base+j*dz
                deck.box((x+1.097,y,z+.189),(2.212,1.151,.146),'Timber')
                for dy in [-.511,.527]:
                    deck.cyl(x,y+dy,z-.107,z+dz+.127,.056,'Steel',6)
                    deck.rod((x,y+dy,z+.333),(x+2.211,y+dy,z+dz-.114),.041,'Steel',6)
                    for z1 in [.729,1.248]:deck.box((x+1.1,y+dy,z+z1),(2.216,.089,.071),'Steel')
            deck.make('Mallorca • bastides',cat,t-1,ready+6-j//2)

