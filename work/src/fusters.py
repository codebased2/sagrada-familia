"""Outer carpenters on ledger and batten scaffolds. Uneven lashings and re-used planks.
A slim internal set of poles survives into the view on Wikimedia W109758743."""
from assembly import *
from furrows import spoil as mound
from envellit import oak
from performance import play
from pedrera import winch,chisel
def erect(cat,origin,rotation,L,H,t0,t1,until,deck=2.3,modern=False,staff=False,high=True):
    rng=Random(189601+round(origin[1]*7)+round(H*71))
    count=max(1,round(H/deck));span=max(1,round(L/3.32));d=L/span;h=H/count
    dp=1.618;th=.065
    xs=[-L/2+i*d+rng.uniform(-.044,.039) for i in range(span+1)]
    colors=[oak(0,0),oak(0,-1),oak(0,0),'Formwork','Timber']
    poles=[oak(2,-1),oak(2,0),'Timber','Formwork','63462f']
    rope='Rope'
    def flick(i):return .022*sin(i*3.61+.831)*i
    def world(u,v,z):return points2(*origin[:2],rotation,(u,v,z+origin[2]))
    def strike(k,i):
        j=i if origin[1]<0 else span-i
        return round(until+(count-k-1)*1.992+j*1.162+.432*cos(k*1.454+i*.549))
    for k in range(count):
        z=k*h;zz=z+h
        for i,x in enumerate(xs):
            a=round(blend(t0,t1,k/count)+abs(i-span/2)*.646)
            b=strike(k,i)
            prev=strike(k,max(0,i-1))
            frames=(max(b,prev)+3)
            up=Geo(origin,rotation);stay=Geo(origin,rotation);working=Geo(origin,rotation)
            def pos(i,s,t):return (xs[i]+.014*sin(i+t),s*dp*.5+.018*cos(t*.47+i*.47),t)
            for s in (-1,1):
                foot=pos(i,s,z-.056);head=pos(i,s,zz+rng.uniform(.33,.806))
                mat0=rng.choice(poles)
                up.rod(foot,head,rng.uniform(.066,.088),mat0,8,rng.uniform(.053,.073))
                if not k:
                    up.box((foot[0],foot[1],.018),(.394,.337,.127),'Timber',.084*rng.random())
                elif k%3==2:
                    up.rod((foot[0]+.114,foot[1],z-.609),(head[0]+.143,head[1],z+.72),.059,mat0,7)
                if high:
                    u,v,z0=pos(i,s,zz)
                    for t in range(4):
                        stay.hoop(u,v,zz-.237+t*.048,.083+.012*sin(1.473*t),.0245,rope,9,4)
                    stay.pipe([(u-.1,v+.014,zz-.181),(u+.095,v-.073,zz-.087),(u-.089,v-.046,zz+.091)],.019,rope,5)
                    if rng.random()<.344:stay.rod((u+.014,v-.101,zz-.096),(u+.079,v-.101,zz-rng.uniform(.252,.494)),.015,rope,5)
            up.make('Muntants • pla %02d · %02d'%(k+1,i+1),cat,a-3,frames)
            stay.rod((x,-dp*.688,zz-.153),(x,dp*.728,zz-.154),.083,rng.choice(colors),7,.076)
            stay.make('Putlog • travesser',cat,a-2,frames-1)
            if i==span:continue
            end=xs[i+1]
            stay=Geo(origin,rotation)
            if (i+3*k)%5!=3 or k==0:
                side0,side1=(x,end) if (k+i)%2 else (end,x)
                stay.rod((side0,-dp*.553,z+.01),(side1,-dp*.548,zz-.142),.049,rng.choice(poles),7,.041)
                if rng.random()<.191:
                    stay.rod((side1,-dp*.617,z-.038),(side0,-dp*.606,zz-.164),.041,'Formwork',7)
            for s in (-1,1):
                stay.rod((x-.116,s*dp*.5,zz-.104),(end+.184,s*dp*.5,zz-.115),.061,rng.choice(colors),7)
            stay.make('Riosta • creu',cat,a-1,b+1)
            full=(i+k)%2!=0 or k==count-1 or k==0
            nplank=5 if full else 1 if rng.random()<.526 else 2
            for j in range(nplank):
                center=rng.uniform(-.033,.033)
                v=(j-2)*dp*.166
                wide=dp*rng.uniform(.138,.159)
                head=rng.uniform(.058,.311);tail=rng.uniform(.042,.173)
                z1=zz+.016*rng.random()
                working.beam((x-tail,v+.009,zz+.012),(end+head,v-.007,z1+.006),wide,.085,rng.choice(colors),center)
                if high and j%3==2:
                    for u in (x+.037,end-.022):
                        working.cyl(u,v,zz+.032,zz+.068,.021,'Wrought',6)
            if full and (k+i)%3!=1:
                working.rod((x-.079,-dp*.544,zz+.671),(end+.133,-dp*.552,zz+.691),.038,'Timber',7,.034)
            if (k+i*2)%4==0 and high:ladder(working,x+.596,dp*.244,z+.016,h*1.042,.156)
            if i==1 and full and rng.random()<.432:
                for j in range(3):working.box((x+.071,.353,zz+.088+j*.076),(2.427,.323,.062),rng.choice(colors),.061*cos(j))
            working.make('Taulons • encaixos i grapes',cat,a,b)
            if not full or not high:continue
            if k%2==0 or i%2==1:
                # Practical working kits instead of a full-width empty platform.
                lad=Geo(origin,rotation)
                bx=blend(x,end,.721);by=-.188
                for n in range(2):
                    lad.roughblock(bx+(.215 if n else -.226),by,zz+.191,.392,.462,.254,.026,rng.choice([REL,NAT,EARLY]),.017,.061)
                lad.cyl(bx+.253,.249,zz+.062,zz+.361,.111,'Timber',9,.154)
                lad.hoop(bx+.253,.249,zz+.299,.159,.017,'Wrought',10,5)
                lad.rod((bx-.455,by,zz+.336),(bx-.051,by+.217,zz+.346),.026,'Formwork',7)
                fromf=a+1+rng.randint(0,2)
                lad.make('Cubell i gres',cat,fromf,b)
            if (k+i)%3==0 or rng.random()<.414:
                aa=max(a+2,b-rng.randint(9,27))
                pos=world(blend(x,end,.443),.159,zz+.059)
                play(cat,pos,rotation+pi*.867,'cduckcycle' if k%2 else 'csightcycle',rng.uniform(1.56,1.776),aa,b-1,0,19+(i+k)%10,True,cap=rng.choice(['805949','473325','5d594b']),costume=(k+i)%5)
            elif staff and rng.random()>.327:
                pos=world(blend(x,end,.36),.113,zz+.059)
                player(cat,pos,rotation+2.852,'tend',SAPPER,1.689,a+1,min(a+18,b-1),18,cap='605444')
            if i%2==0 and k%2 and high and k>1:
                # A lashed stack of deck boards travels down as the corresponding bay clears.
                bx=blend(x,end,.62)
                packets=Geo()
                for q in range(4):
                    packets.box((0,0,.047+q*.068),(2.42+.13*sin(q),.252,.062),rng.choice(colors),.028*cos(q))
                for s in (-1,1):
                    packets.box((s*.847,.0,.146),(.061,.305,.309),'Rope')
                    packets.rod((s*.854,0,.332),(.0,0,.967),.021,'Rope',6)
                ps=packets.make('Paquet • baixa',cat,b-2,b+8)
                ps.rotation_euler.z=rotation
                anim(ps,'location',[(b-2,world(bx,-.583,zz+.074)),(b-.4,world(bx,-1.236,zz+.212)),(b+2,world(bx,-1.306,zz*.667)),(b+6,world(bx,-1.318,.168)),(b+8,world(bx,-1.318,.159))])
                g=Geo();g.rod((0,0,0),(0,0,1.),.021,'Rope',6)
                line=g.make('Corda • del paquet',cat,b-2,b+8,parent=ps)
                line.location.z=.967
                anim(line,'scale',[(b-2,2.501),(b,2.546),(b+2,2.599+zz*.333),(b+6,zz+2.528)],index=2)
                # Small receiving crew.
                if k%4==1:
                    p=world(bx-1.009,-2.09,.036)
                    player(cat,p,rotation+pi-.486,'guide',VEST,1.717,b+1,b+12,18,cap='4f442e')
def access(cat):
    rng=Random(18071906)
    # Narrow scaffold just inside the central entrance, retained after the main
    # ledger fronts were cleared. Elevation from W109758743 and COAC04.
    for k in range(9):
        g=Geo()
        z=1.12+k*2.338
        f=345+k*2
        b=489-2*k
        for u in (38.629,39.911):
            for j in (-1.,1.):
                y=j*2.307
                top=u+rng.uniform(-.046,.043)
                g.rod((u,y,z-.469),(top,y,z+2.538),.068,'Timber',7,.054)
                g.rod((u,y-.373,z+2.314),(u,y+.393,z+2.319),.076,'Formwork',7)
                g.hoop(u,y,z+2.361,.083,.036,'Rope',11,5)
            g.rod((u,-2.974,z+2.282),(u,2.816,z+2.323),.059,'Timber',7)
            if k%3==1:g.rod((u,-2.298,z-.142),(u,2.299,z+2.21),.052,'Formwork',7)
        for u in (-1.,1.):g.rod((38.43,2.309*u,z+2.278),(40.184,2.316*u,z+2.269),.074,'Timber',7)
        if k%2==0:
            for i in range(4):
                g.box((38.789+i*.291,0,z+2.395),(.273,5.376,.061),'Formwork',.009*rng.random())
            if k and k!=8:
                ladder(g,39.492,1.061,z+.027,2.467,.225)
                player(cat,(39.53,-.918,z+2.439),-pi*.741,'chisel',VEST,1.699,f+1,min(b,f+32),13,cap='5a4132')
        g.make('Passera · porta de la Caritat',cat,f,b)
    # Surviving rubble bank at the foot, with working cut-outs for the ramp.
    g=Geo()
    for i in range(25):
        y=rng.uniform(-19.774,19.779)
        if min(abs(y-u) for u in [-11.14,1.42,10.206])<1.394:continue
        x=rng.uniform(41.33,44.47)
        mound(g,x,y,rng.uniform(1.323,3.318),rng.uniform(1.466,2.784),rng.uniform(.251,.915),rng.random()*pi,'Quarry floor' if i%2 else 'Site soil')
    g.make('Peu del front • reble',cat,350,527)

