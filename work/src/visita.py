"""Carrer de la Marina after its pedestrian conversion. The pale radii in
eixample.marina are the setting-out lines for the curved stone seats here.
The size and arrangement of the entrance pens and screen are illustrative.
"""
from barris import station,unroll,parcel,level,grow
from company import *
from random import Random
CARRER='01 • Barcelona/16   Del parc al temple'
MIRAR='01 • Barcelona/17   Visitants a Marina'
AXIS=52.43
def ground(x,y):
    # smooth accessible apron joins the raised part of the paved fan.
    return (x,y,level(x,y)+blend(.048,.216,ease((x-53.94)/2.383)))
def reception(g,rng):
    buff=pbr('Marina • sòcol','bdab91','granite_tile',3.61,.512,.022,.769,.388,.001)
    blocks=[pbr('Marina • panot '+s,s,'granite_tile',3.13,.627,.023,.751,.379,.001) for s in ('ad9e8d','ac9f8d','afa294','a69b8b','aea495')]
    for i in range(26):
        x=44.081+i*.472
        for j in range(54):
            y=-48.65+j*1.781
            q=g.verts([ground(x+u*.472,y+v*1.781) for u,v in [(0.,0.),(1.,0.),(1.,1.),(0.,1.)]])
            g.fc((q,q+1,q+2,q+3),rng.choice(blocks),True)
    metal=mat('Marina • reixa','464b47',.517,.451)
    silver=mat('Marina • xapa','777c79',.388,.526)
    fin=mat('Marina • acer clar','a9b3b0',.226,.618)
    glass=mat('Marina • vitrall a l’entrada','718484',.167,.382)
    bs=glass.node_tree.nodes['Principled BSDF']
    bs.inputs['Coat Weight'].default_value=.393
    bs.inputs['Transmission Weight'].default_value=.137
    # Rough cut stone plinth. Two openings and a separate delivery gate.
    for a,b in ((-44.71,-30.91),(-23.5,-13.42),(-8.76,13.674),(21.696,41.675)):
        size=ceil((b-a)/1.34)
        for j in range(4):
            start=a
            for i in range(size+1):
                end=min(b,start+((b-a)/size)*(.5 if j%2 and not i else 1.))
                g.box((AXIS,.5*(start+end),.199+j*.271),(.567+rng.uniform(-.027,.027),end-start-.017,.268),buff)
                start=end
                if start>b-.025:break
        g.box((AXIS,(a+b)*.5,1.172),(.651,b-a,.123),buff)
        nv=round((b-a)/.141)
        for i in range(nv):
            y=blend(a,b,(i+.5)/nv)
            h=3.237+.22*cos(y*.143)
            g.box((AXIS,y,(1.23+h)/2.),(.096,.046,h-1.23),metal if i%6 else silver)
            if i%2==1:g.box((AXIS,y,h+.068),(.114,.086,.137),silver)
        for z in [1.316,2.707]:
            g.rod((AXIS,a,z),(AXIS,b,z),.058,metal,7)
    # Glass-roofed control points, different heights and rhythm.
    for n,y in enumerate([-27.138,-11.092,17.713]):
        l=6.657 if n!=1 else 3.711
        for x in [46.29,51.92]:
            for i in range(4):
                u=y+l*(i/3-.5)
                g.cyl(x,u,.0,3.184,.092,metal,9)
                if i<3:
                    g.box((x,y+l*((i+.5)/3.-.5),3.177),(.192,l/3,.184),silver)
        for i in range(7):
            u=y+(l+.46)*(i/6-.5)
            g.beam((45.948,u,3.188),(52.598,u,3.319),.146,.134,silver)
            if i<6:
                g.panel([(x,t,z) for x,t,z in [(45.864,u,3.228),(52.641,u,3.368),(52.641,u+(l+.46)/6,3.368),(45.864,u+(l+.46)/6,3.228)]],glass)
        g.box((52.61,y,3.279),(.161,l+.47,.361),metal)
        g.box((52.702,y,3.262),(.041,l*.286,.268),'197165')
        for dx in [.0,2.43]:
            for i in range(3):
                g.box((47.615+dx,y+l*(i-1.)*.293,.569),(.557,.153,1.147),silver)
                g.box((47.615+dx,y+l*(i-1.)*.293,1.121),(.562,.148,.113),'32483b')
    # Stanchions, fabric tapes, small signs and steel bins.
    for a,b in [(-41.725,-29.624),(-25.259,-17.344),(16.137,34.683)]:
        for j in range(4):
            x=53.037+j*.984
            cnt=ceil((b-a)/2.43)
            for i in range(cnt+1):
                y=blend(a,b,i/cnt)
                z=ground(x,y)[2]
                g.cyl(x,y,z,z+.049,.192,metal,10)
                g.cyl(x,y,z,z+.982,.034,fin,8)
                if i<cnt:
                    v=blend(a,b,(i+1)/cnt)
                    g.beam((x,y,z+.919),(x,v,ground(x,v)[2]+.919),.024,.072,'393f43' if j!=3 else '8d4942')
        x=56.722
        z=ground(x,b)[2]
        g.cyl(x,b,z,z+2.819,.062,metal,8)
        g.box((x,b,z+2.313),(.083,.708,1.059),'4f625b')
        g.box((x+.048,b,z+2.584),(.012,.584,.068),'edefe7')
        g.cyl(x,b+.897,z,z+.917,.361,metal,13,.304)
def planted(g,rng,x,y,k):
    z=ground(x,y)[2]
    rim=mat('Marina • jardineres de xapa','7a807a',.452,.284)
    g.lathe(x,y,[(z,.625),(z+.062,.671),(z+.074,.797),(z+1.046,.798),(z+1.081,.772),(z+1.062,.746),(z+.969,.73)],rim,24,smooth=True)
    g.cyl(x,y,z+.941,z+.976,.736,'514333',15)
    angle=rng.random()*T
    for j in range(124):
        a=angle+j*2.40
        u=rng.uniform(.163,.664)
        h=rng.uniform(.166,.318)
        g.panel([(x+t*cos(a)-p*sin(a),y+t*sin(a)+p*cos(a),z+.969+v) for t,p,v in [(u,0,.0),(u+.05,.031,h*.514),(u+.109,.0,h),(u+.059,-.022,h*.417)]],rng.choice(['49562f','777449','657352','484b2e']))
    grow(CARRER,x,y,z+.911,rng.uniform(2.93,3.91),[0,3,1,3,2][k%5],1245,1441,False,angle,.728,.749)
def seats(g,rng):
    stones=[]
    pots=[]
    silver=mat('Marina • granit massís','928877',.739,.051)
    for sign in (-1.,1.):
        for k,(R,start,count) in enumerate(((62.03,.103,4),(70.62,.426,5),(76.34,.177,4),(73.48,.61,3))):
            for j in range(count):
                s=sign*(start+(j+.5)*2.172/R)
                x=R*cos(s);y=R*sin(s)
                z=ground(x,y)[2]
                if abs(y)>49.:continue
                a=pi*.5+s
                stones.append((x,y,a))
                g.box((x,y,z+.144),(1.851,.474,.299),'756f65',a)
                g.box((x,y,z+.308),(2.111,.673,.354),silver,a)
                g.box((x,y,z+.492),(2.097,.659,.039),'aea595',a)
            for j in [-1.,count+1.41]:
                s=sign*(start+j*2.172/R)
                x=R*cos(s);y=R*sin(s)
                if 58.2<x<79. and abs(y)<48.91:
                    pots.append((x,y))
                    planted(g,rng,x,y,k+int(j))
        for j in range(6):
            y=sign*(6.925+6.82*j);x=59.52+sin(y*.37)
            if any(hypot(x-u,y-v)<1.88 for u,v in pots):continue
            pots.append((x,y))
            planted(g,rng,x,y,j)
    return stones,pots

def visitors(stones,pots,rng):
    from silenci import observe
    names=['man-in-denim-jacket','middle-aged-man','young-man-in-leather-jacket','man-in-sweater','man-in-bomber-jacket','tourist-with-camera',
        'realistic-middle-aged-woman','woman-in-casual-clothes','woman-in-sweater','man-in-casual-clothes','chinese-woman-in-casual-clothes','female-office-worker']
    names=[n for n in names if exists(n)]
    src=[]
    for i,name in enumerate(names*2):
        ref=observe(name,0.,0.,.0,1.,1894+i,rng.uniform(.216,.541) if i<6 else rng.uniform(.033,.447))
        delay=rng.uniform(-31.,41.)
        for c in channels(ref.data.shape_keys):
            for key in c.keyframe_points:key.co.x=1339.+.47*(key.co.x-912.)+delay
            c.update()
        src.append(ref)
    available=[]
    for ob in sc.objects:
        if 'Pollard' in ob.name and 52.<ob.location.x<81.:available.append(tuple(ob.location)[:2])
    placed=[]
    def stop(x,y,a):
        if any((x-u)**2+(y-v)**2<.469 for u,v in placed):return
        if any((x-u)**2+(y-v)**2<1.434 for u,v in pots):return
        if any((x-u)**2+(y-v)**2<.481 for u,v in available):return
        if any((x-u)**2+(y-v)**2<1.626 for u,v,d in stones):return
        ref=rng.choice(src)
        c=obj('A l’entrada • '+ref.data.name,ref.data,MIRAR)
        c.location=ground(x,y)
        c.rotation_euler.z=a
        height=rng.uniform(1.537,1.894)
        if rng.random()<.064:height*=rng.uniform(.783,.892)
        c.scale=V(ref.scale)*height
        placed.append((x,y))
    # Timed admission queues and the groups looking up at the cypress.
    for start,end in [(-41.14,-30.77),(-24.69,-18.62),(17.92,32.676)]:
        for j in range(3):
            x=53.523+.984*j
            y=start+rng.uniform(.0,.736)
            while y<end:
                if rng.random()<.881:stop(x+rng.uniform(-.151,.143),y,(pi if j%2 else 0.)+rng.uniform(-.746,.736))
                y+=rng.uniform(.809,1.113)
    for i in range(139):
        x=rng.uniform(58.941,62.02) if i<44 else rng.uniform(65.219,80.441)
        y=rng.uniform(-41.525,39.51)
        if i%4==1 and abs(y)>22.14:continue
        yaw=rng.random()*T
        for j in range(rng.randint(2,7)):
            a=yaw+1.387*j;r=rng.uniform(.476,1.014)
            u=x+r*cos(a);v=y+r*sin(a)
            face=-pi/2+atan2(v,u)+rng.uniform(-.44,.457)
            stop(u,v,face if rng.random()>.456 else a-pi/2+rng.uniform(-.383,.365))
    for i in range(55):
        x=rng.uniform(44.72,51.42);y=rng.uniform(-21.,35.)
        if -13.5<y<-8.61 or 13.216<y<22.:continue
        stop(x,y,-pi/2+atan2(y,x)+rng.uniform(-.481,.433))
    for ob in src:D.objects.remove(ob,do_unlink=True)
    # Two clear through lanes. All keep their feet on the changing grade.
    n=0
    choices=['man-in-casual-clothes','woman-in-sweater','walking-pedestrian-man','walking-pedestrian-woman','woman-in-casual-clothes','man-in-denim-jacket']
    choices=[k for k in choices if exists(k)]
    for j,x in enumerate((57.374,58.231,63.667,64.473)):
        direction=(-1. if j%2 else 1.)
        steps=7+j%3
        for i in range(39):
            y0=-42.68+2.949*i+rng.uniform(-.523,.816)
            if rng.random()<.384:continue
            name=choices[(j+3*i+int(4*sin(y0)))%len(choices)]
            h=rng.uniform(1.51,1.868)
            f0=1292;f1=1370
            pos=[]
            for t in range(f0,f1+1,6):
                u=x+.098*sin(i*2.+t*.074)
                v=(y0+(t-1318)*.724*h/steps)*direction
                pos.append((t,ground(u,v)))
            if min(q[1][1] for q in pos)<-47.316 or max(q[1][1] for q in pos)>45.624:continue
            p=pos[0][1];q=pos[-1][1]
            ref=player(MIRAR,p,pi if direction>0. else .0,'walk',name,h,1245,1441,steps,(i%3)*2)
            # Continue through the dawn long shot at a steadier speed.
            if abs(q[1])<33:
                pos.extend((t,ground(x,q[1]+direction*.0511*(t-f1))) for t in (1381,1404,1440))
            anim(ref,'location',pos)
            n+=1
    note('Marina',len(placed),'at the door and the plaza',n,'walking')
def marina():
    g=Geo()
    rng=Random(62283)
    reception(g,rng)
    stones,pots=seats(g,rng)
    g.make('Accés de Marina • escocells i controls',CARRER,1245)
    visitors(stones,pots,rng)

