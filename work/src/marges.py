"""The last smallholdings, staggered along private passages off Mallorca.
An interpreted planting based on the local photographs and survey. Ruts follow
the slope. Garden boundaries turn back from openings to the cross street."""
from assembly import *
from groves import garden_mat,grow
from random import Random
from functools import lru_cache
from font import plaster
@lru_cache(None)
def stalk(i):
    return mat('Tiges · '+str(i),['737335','827744','939550','636728','796b36','646133','736235'][i],.707)
def leafhead(g,x,y,z,r,key,detail=1,shape=1.):
    # Cupped radial blades, bent around the new growth at each centre.
    rng=Random(key)
    count=11 if detail==1 else 19 if detail>=2 else 7
    a0=rng.random()*T
    choice=rng.choice([[0,2,4],[0,4,5],[1,2,6],[0,1,4],[2,4,6]])
    if detail:
        g.sphere((x,y,z+r*.617*shape),(.381*r,.346*r,.371*r*shape),garden_mat(choice[0],True),6,4,.17)
    for i in range(count):
        a=a0+2.396*i+rng.uniform(-.137,.137)
        ds=cos(a);sn=sin(a)
        radius=r*(.429+.751*(1-i/count))*rng.uniform(.68,1.13)
        height=shape*r*(.57+.416*i/count)*rng.uniform(.677,1.483)
        w=radius*rng.uniform(.231,.415)
        def p(t,b,h):
            rr=t*radius
            return (x+rr*ds-b*w*sn,y+rr*sn+b*w*ds,z+h*height)
        m=garden_mat(rng.choice(choice),True)
        if detail:
            points=[p(.0,.0,.113),p(.541,-.973,.632),p(.692,.0,.83),p(.531,.931,.784),p(1.,-.066,.568+rng.uniform(-.284,.381))]
            g.add(points,[(0,1,2),(0,2,3),(2,1,4),(3,2,4)],m,True)
        else:
            g.panel([p(.0,.0,.041),p(.611,-.931,.936),p(1.,.022,.523),p(.513,1.,.876)],m,None,True)
def brush(g,x,y,z,w,key):
    rng=Random(key)
    base=garden_mat(rng.choice([0,2,4,6]),True)
    # Tamarisk and native grasses at the verge. No faceted topiaries.
    for k in range(5):
        a=rng.random()*T;dx=cos(a)*w;dy=sin(a)*w
        h=rng.uniform(.536,1.518)*w
        g.rod((x,y,z-.361*w),(x+dx*.743,y+dy*.743,z+h),.027,'65502d',5,.011)
        for i in range(7):
            t=(i+1)/7
            xx=x+dx*.761*t;yy=y+dy*.761*t;zz=z+h*t
            u=rng.uniform(-.512,.598)*w;v=rng.uniform(-.372,.476)*w
            leafhead(g,xx+u*.553,yy+v*.531,zz-.137*w,rng.uniform(.185,.347)*w,key*36+7*k+i,0,.878)
def rows(g,pt,w,h,key,green,near):
    rng=Random(21516+key*21)
    count=max(7,round(w/rng.uniform(1.046,1.697)))
    wet=rng.choice([0,0,1,2])
    bed=pbr('Hort   '+str(wet),['775a40','675138','73683d'][wet],'dirt_aerial_03',3.49+.31*wet,.559,.031,.738,.587,.0042)
    for k in range(count):
        if rng.random()<.094:continue
        u=w*((k+.476)/count-.5)
        hi=.461*h-rng.uniform(.13,1.247);lo=-.452*h+rng.uniform(.14,1.04)
        size=rng.uniform(.242,.47)
        m=rng.choice([3,2,0,1,4,2,4,6,6])
        nu=round((hi-lo)/(.827 if near else 1.576))
        block=0
        for j in range(nu+1):
            v=blend(lo,hi,j/nu)+rng.uniform(-.063,.065)
            xx=u+.111*sin(v*.427+key)+.029*sin(v*1.68)+rng.uniform(-.036,.049)
            spread=size*(.794+rng.random()*.382)
            heights=[-.057,.087,.139,.081,-.056]
            lift=min(1.,float(j),float(nu-j))
            pts=[pt(xx+spread*dx,v,heights[i]*lift+.078+rng.uniform(-.023,.024)) for i,dx in enumerate([-1.,-.658,.0,.641,1.])]
            index=g.verts(pts)
            if j:
                for p in range(4):g.fc((block+p,block+p+1,index+p+1,index+p),bed,True)
            block=index
            if not green or not lift or rng.random()<.136:continue
            a,b,c=pt(xx+rng.uniform(-.118,.139),v,.153)
            if near:
                rad=rng.uniform(.215,.431)
                leafhead(g,a,b,c,rad,3+key*528+k*33+j,1 if k%3 or j%2 else 0,1.+.526*wet)
                if m in [3,4] and j%3==1 and key%4==0:
                    g.rod((a-.104,b,c-.151),(a+.167,b,c+1.517),.027,stalk(3),5,.017)
            else:leafhead(g,a,b,c,.41,3+key*576+k*33+j,0,.773)
    if near:
        for i in range(116):
            x,y,z=pt(rng.uniform(-.5,.5)*w,rng.choice([-.472,.481])*h+rng.uniform(-.441,.446),.027)
            if rng.random()<.653:leafhead(g,x,y,z,rng.uniform(.088,.273),key*167+i,0,1.374)
            else:g.sphere((x,y,z),(.081,.115,.061),rng.choice(['84705e','705c42','8a7557']),5,3,.486)
def lines(g,origin,destination,width,color,seed,sides=.13,h=.094):
    rng=Random(seed);dx,dy=(destination[k]-origin[k] for k in range(2))
    count=max(4,round(hypot(dx,dy)/.713));v=atan2(dy,dx)
    start=0
    for i in range(count+1):
        f=i/count;x=origin[0]+dx*f;y=origin[1]+dy*f
        t=sin(i*.127+seed)*sides+sin(i*.29)*.279*sides
        pts=[]
        for k in [-1.,-.728,0,.728,1.]:
            e=t+width*k*rng.uniform(.391,.536)
            xx=x-e*sin(v);yy=y+e*cos(v)
            pts.append((xx,yy,level(xx,yy)+h+(.002 if not k else -.009 if abs(k)<1 else -.094)))
        j=g.verts(pts)
        if i:
            for k in range(4):
                a=start+k;b=j+k
                g.fc([a,b,b+1,a+1],color,True)
        start=j
def passatge(cat,era='historic'):
    # Catastro 1139306DF3813G faces the west edge of the passage. The remaining
    # frontages give a skew of about 0.022. CAT1668 guides the opposite edge.
    from milieu import handbarrow,pot
    def xy(u,y,z=.0):
        x=-18.617-.02254*(y+125.)+u
        return x,y,level(x,y)+z
    def pt(u,y):return xy(u,y)[:2]
    rng=Random(18970427)
    road=pbr('Terra del passatge','98785c','gravel_ground_01',4.716,.474,.041,.899,.789,.006)
    rut=pbr('Empremtes de carro','765940','dirt_aerial_03',3.413,.62,.027,.876,.571,.004)
    edge=plaster(3)
    g=Geo()
    lines(g,pt(.114,-191.),pt(-.098,-76.147),5.778,road,111,.031,.157)
    for s in [-1,1]:
        lines(g,pt(s*.736,-190.),pt(s*.791,-77.42),.317,rut,11,.299,.175)
        lines(g,pt(s*2.037,-189.),pt(s*1.776,-77.139),1.059,edge,411,.137,.213)
        for k in range(92):
            y=-189.654+1.216*k;v=s*1.491
            g.beam(xy(v,y,.151),xy(v,y+1.201,.15),.239,.151,rng.choice([plaster(1),plaster(5),edge]))
    g.make('Passatge de Font • primera pavimentació',cat,268,576)
    # Keep the frontage gates open toward the pressure line of 1894.
    for j,(x1,x2,y0,y1,when,last) in enumerate([(-21.617,-22.152,-104.284,-80.914,282,465),(-15.877,-16.172,-130.416,-78.704,272,433),(-15.654,-15.931,-157.567,-130.37,316,447),(-21.887,-21.601,-121.914,-111.333,302,464)]):
        g=Geo();n=round((y1-y0)/1.36);wall=rng.choice([plaster(2),plaster(6),plaster(0)])
        side=1 if j in [0,3] else -1
        for i in range(n):
            y=blend(y0,y1,i/n);yy=blend(y0,y1,(i+1)/n)
            x=blend(x1,x2,i/n);xx=blend(x1,x2,(i+1)/n)
            def p(a,b,z):return (a,b,level(a,b)+z)
            if i in (3,4,n-4):continue
            h=1.217+.132*j
            g.beam(p(x,y,.5*h),p(xx,yy,.5*h),.257,h+.116,wall)
            g.beam(p(x,y,h+.061),p(xx,yy,h+.067),.318,.114,'914f33')
            if i%4==0 or i in [2,5]:
                g.box(p(x,y,h*.536),(.416,.444,h*1.264),wall)
                g.box(p(x,y,h*1.17),(.527,.518,.131),'864a36')
            for k in range(3):
                a=x-side*rng.uniform(.106,.774);b=y+rng.uniform(-.735,.651)
                if rng.random()<.486:brush(g,a,b,level(a,b)+.093,rng.uniform(.423,1.544),i*31+j*9+k)
            if (i+1)%7==1:grow(cat,x-side*1.06,y,level(x,y)-.126,rng.uniform(4.365,9.214),rng.choice([1,2,4]),when,last,True,1.417*i)
        g.make('Tapia i vinya • '+str(j),cat,when,last)
    # Orient actual front yards toward the surviving lane rather than the entire block.
    g=Geo()
    lines(g,(-22.317,-104.313),(-56.998,-109.61),1.712,road,611,.213,.114)
    lines(g,(-22.418,-117.817),(-57.133,-119.683),1.212,road,661,.243,.129)
    lines(g,(-16.237,-115.843),(52.136,-117.681),1.292,road,699,.841,.155)
    lines(g,(-20.366,-86.718),(55.569,-80.735),2.273,road,411,.663,.127)
    for x,y,a in [(-23.98,-105.032,.361),(-25.83,-102.917,-.613),(-16.81,-99.127,1.513)]:
        handbarrow(g,x,y,level(x,y)+.12,a)
        for k in range(3):pot(g,x+k*.547,y+.734,level(x,y)+.113,.213)
    g.make('Carril per als horts',cat,287,445)
    for a,b,u,y0,y1 in [(297,361,-1.86,-96.,-104.),(325,431,-.772,-91.,-110.3),(345,464,1.224,-125.,-97.11),(377,468,-1.651,-120.4,-107.703)]:
        transit(cat,xy(u,y0,.239),xy(u,y1,.239),a,b,VEST,rng.uniform(1.631,1.813),period=13,cap='574d45')
    note('Passatge de Font i els horts de Mallorca')
