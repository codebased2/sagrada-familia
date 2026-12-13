"""The high suspended travelling platform, repeated lifting of the two runners.
Independent staging is driven by a continuous lift above the central timber tower.
Positions interpolate the levels in AFCEC and the photographs of the 1920s."""
from assembly import *
from envellit import oak
from bell import lift,bellsize
from farga import patinated
STOPS=[(381.,43.36),(389.,43.36),(395.,48.78),(415.55,48.78),(420.55,54.451),
       (423.,54.451),(427.,59.56),(429.,59.56),(433.,65.156),(435.75,65.156),
       (440.5,70.274),(443.71,70.274),(449.,75.264),(454.58,75.264),
       (461.29,80.616),(476.,80.616),(481.62,86.201),(488.94,86.201),
       (495.32,91.317),(499.43,91.317),(505.,96.464),(507.,96.464),(511.39,102.318),(519.,102.318)]
def height(t):
    if t<=STOPS[0][0]:return STOPS[0][1]
    for (a,u),(b,v) in zip(STOPS,STOPS[1:]):
        if t<=b:return blend(u,v,ease((t-a)/(b-a)))
    return STOPS[-1][1]
def engage(z):
    if z<42:return int(lift('N',1,z)-7)
    return next((f for f in range(375,522) if height(f)>=z),511)
def spine(cat):
    rng=Random(816648)
    # The centre truss is a load path down to the first of the masonry walkways.
    dark=oak(2,-1);sand=oak(2,-1);iron=patinated('Pavó i òxid')
    timber=[dark,sand,'Timber','Timber','Formwork']
    def space(z):return 3.098+.0193*max(z-56.,0.)
    def pt(z,i,j,dx=0.,dy=0.):return (i*space(z)+dx,j*1.501+dy,z)
    count=22;origin=(33.52,.0,0.)
    for i in range(count):
        z=blend(35.817,103.572,i/count);top=blend(35.817,103.572,(i+1)/count)
        a=engage(top-1.176)-4 if i>1 else 347+i*8
        b=524-int((i+.57)*.384)
        # Three individual longitudinal standards with overlapping splices.
        for item in range(2):
            g=Geo(origin,pi/2)
            for side in [-1,1]:
                if not item:
                    for u in (-1,0,1):
                        g.beam(pt(z-.29,u,side),pt(top+.143,u,side),.206,.196,rng.choice(timber))
                        if i>0:
                            g.beam(pt(z-.342,u,side,.133),pt(z+.812,u,side,.135),.09,.253,dark)
                            for h in (.143,.561):g.rod(pt(z+h,u,side,0.,.162),pt(z+h,u,side,0.,-.163),.036,iron,6)
                    for u in (-1,1):
                        # Two side ties are fixed into the nearest belfry rib.
                        ext=max(4.96,7.59-bellsize('N',1,z)[0]+.394)
                        if z<87.0:
                            g.beam(pt(z+.087,u,side),(u*ext,side*1.512,z+.071),.197,.183,rng.choice(timber))
                            g.rod(pt(z+.144,u,side),(u*ext,side*1.512,z-1.618),.099,dark,6)
                    continue
                for u in (-1,0,1):
                    g.beam(pt(top-.154,u,side),pt(top-.157,u,0),.161,.187,rng.choice(timber))
                g.beam(pt(top-.069,-1,side,-.481,.119*side),pt(top-.082,1,side,.551,.119*side),.18,.171,rng.choice(timber))
                for u in [-1,0]:
                    delta=.144*side
                    g.rod(pt(z-.033,u,side,0,delta),pt(top-.061,u+1,side,0,delta),.065,rng.choice(timber),6)
                    if (u+i)%3!=0:g.rod(pt(z+.011,u+1,side,0,-delta),pt(top-.013,u,side,0,-delta),.051,rng.choice(timber),6)
                if i%3==0:
                    for j in range(4):
                        g.beam(pt(top+.054,-1,side,-.198,-side*(j+.187)*.297),pt(top+.051,1,side,.136,-side*(j+.187)*.297),.278,.081,rng.choice(timber))
                else:
                    for j in range(2):
                        g.beam(pt(top+.024,-1,side,-.236,-side*j*.318),pt(top+.021,1,side,.265,-side*j*.318),.306,.097,rng.choice(timber))
            if item:
                # Open diagonal flights leave a negative shape between the middle decks.
                s=(-1)**i
                for e in [-1,1]:g.rod((s*2.039,.237*e,z-.174),(s*.359,.237*e,top+.382),.052,sand,6)
                for j in range(11):
                    x=s*(2.051-1.649*j/10);zz=z-.083+j*.314
                    g.rod((x,-.252,zz),(x,.252,zz),.028,dark,6)
            g.make('Torre central • muntants' if not item else 'Torre central • diagonals',cat,a+item,b-item)
def moving(cat):
    rng=Random(1851893)
    m=oak(2);gold=oak(1,-1);iron=patinated('Pavó i òxid')
    wood=[m,gold,'Timber',m,'Formwork']
    # Two plates travel on the timber standards. Bridle, rollers and head pulley follow the same curve.
    root=empty('Grua de pont • cota del carro',cat)
    anim(root,'location',[(f/2,(33.52,0,height(f/2))) for f in range(757,1039)])
    root.rotation_euler.z=pi/2
    def stage(name,sec,lo=381,hi=517,offset=0):
        o=sec.make(name,cat,lo,hi,parent=root)
        if offset:
            anim(o,'location',[(lo,(0,0,-offset)),(lo+1,(0,0,0.)),(hi-2,(0,0,0)),(hi-1,(0,0,offset*.397))])
        return o
    w=9.432
    # A pair of timber girders at the working surface and two tied rails for the trolley.
    for side in [-1,1]:
        y=side*1.508
        for k,(u,v,lo,hi) in enumerate([(-3.214,3.214,376,515),(-w,-3.214,377,513),(3.214,w,378,514),(-12.58,-w,379,452),(w,12.519,380,455),(-17.714,-12.58,380,445),(12.519,17.688,380,448)]):
            g=Geo();z=5.123
            length=v-u
            pieces=max(2,round(length/1.716))
            g.beam((u,y,.134),(v,y,.134),.177,.231,rng.choice(wood))
            g.beam((u,y,z),(v,y,z),.185,.249,rng.choice(wood))
            g.beam((u,y,z+.454),(v,y,z+.454),.144,.128,iron)
            g.beam((u,y,z+.534),(v,y,z+.534),.064,.057,iron)
            for j in range(pieces):
                x=blend(u,v,j/pieces);xx=blend(u,v,(j+1)/pieces)
                g.beam((x,y,z-.068),(xx,y,z+.463),.071,.104,rng.choice(wood))
                if j%2==0:g.beam((x,y,z+.493),(xx,y,z-.062),.092,.104,rng.choice(wood))
                g.rod((x,y,z+.069),(x,0,z+.061),.078,rng.choice(wood),6)
                # Tension rods in the end bays. The other members are joined to the saddles.
                for yy in [-.287,.0,.287]:
                    g.beam((x-.024,y+yy,.288),(xx+.019,y+yy,.291),.262,.106,rng.choice(wood))
                if j%2==1:g.rod((x,y,.191),(xx,y,z-.231),.023,'Cable',5)
            if k:
                posts=[u if u<0 else v,(u+v)*.5] if k>2 else ([-8.571,-5.847] if k==1 else [5.847,8.571])
            else:posts=[-3.112,3.112]
            for x in posts:
                g.beam((x,y,-.493),(x,y,z+.146),.163,.166,rng.choice(wood))
                g.rod((x,y,.941),(x,side*.238,z-.291),.06,rng.choice(wood),6)
                for t in [-1.,1.]:
                    if abs(x+t*.938)>v+.056 and k==0 or x+t*.938<u-.046 and k==0:continue
                    if k and abs(x+t*.938)>max(abs(u),abs(v))+.057:continue
                    g.rod((x,y,z-1.691),(x+t*.938,y,z-.061),.066,rng.choice(wood),7)
                g.beam((x,y,z-.164),(x,0,z-.157),.201,.166,gold)
                g.beam((x,y,.794),(x,0,.819),.145,.207,rng.choice(wood))
                # Metal pins, butt blocks, wedged joints.
                for h in [.031,.855,3.446,4.874]:
                    g.rod((x,y-.153,h),(x,y+.152,h),.042,iron,7)
                    g.box((x,y+.114*side,h),(.148,.048,.169),iron)
                brace=math.copysign(.98,x)
                g.beam((x,y,-.322),(x-brace,y,.193),.141,.145,m)
            if not k:
                for u0 in (-3.096,3.096):
                    for j in range(2):
                        x=u0+(j-.5)*.306
                        g.box((x,y,-.526),(.125,.396,1.866),m)
                        g.box((x,y,-.628),(.157,.429,.207),iron)
                    for h in [.617,.934,1.231]:
                        if u0<0:g.rod((u0,y,h),(-u0,y,h+.007),.02,'Rope',5)
                for j in range(17):
                    x=(j-8)*.282
                    g.box((x,y*.485,.263),(.265,1.571,.127),rng.choice(wood))
                for u0 in (-3.158,3.158):
                    g.rod((u0,y,-.927),(u0,y,-1.457),.105,'Wrought',7)
                    g.rod((u0,y,-1.304),(u0,y,-1.547),.227,iron,7)
            stage('Pont • carril central' if not k else 'Pont • extrem de la biga',g,lo+int(side>0),hi-(1 if side<0 else 0),.327 if k else .081)
    g=Geo()
    # Light two-way yoke and counterstays, a common work platform, rather than a second fixed crane.
    for side in [-1,1]:
        for d in (0.,.069):
            g.rod((side*6.237,1.51,5.428+d),(.351,1.52,7.763+d),.026,'Cable',5)
        g.rod((side*6.163,-1.5,5.337),(.354,1.52,7.781),.021,'Cable',5)
    g.rod((.346,1.51,5.162),(.353,1.515,7.816),.126,gold,9,.101)
    g.rod((.347,1.51,7.671),(.347,1.51,7.81),.137,iron,8)
    stage('Capçal i tirants',g,419,514)
    for s,b in [(-1.,444),(1.,447)]:
        g=Geo()
        for y in [-1.506,1.506]:
            g.rod((.352,1.514,7.724),(15.806*s,y,5.289),.039,'Cable',6)
            g.rod((15.806*s,y,5.064),(15.806*s,y,5.342),.078,iron,7)
        stage('Contratirants de volada',g,419,b)
    return root

def cordeta(cat,deck,blocks,stage):
    # Thin lanyard at the trip on the hook. During the release the point of the pull
    # follows the same constrained wrist samples as the receiving mason's sleeve.
    from performance import samples
    actor=samples('cseat')
    ref=V((37.718,-15.927,deck+.001))
    coords=[]
    for (f,b),(_,s) in zip(blocks,stage):
        a=V(b)+V((.056,-.064,-.328))
        initial=V(s)+V((.355,-.479,.614))
        u=V(actor['rhand'][int(clamp(f-392,0,26))])
        wrist=ref+V((-u.x,-u.y,u.z))*1.758
        wrist+=V((-.029,.016,.059))
        k=ease((f-408.)/4.)
        p=initial.lerp(wrist,k)
        p=p.lerp(a+V((.073,-.341,-.773)),ease((f-415.)/2.))
        sag=(.076+.049*sin(.843*f))*(1-ease((f-410.)/3.))+.027
        q=[]
        for i in range(13):
            t=i/12;w=sin(pi*t)
            q.append(a.lerp(p,t)+V((.053*w,-sag*1.4*w,-sag*w)))
        g=Geo()
        g.pipe(q,.0137,'Rope',7)
        for j in range(3):
            g.hoop(p.x,p.y,p.z+.014*j,.021,.0097,'9a6334',8,6)
        coords.append((f,np.array(g.v,'f')))
    o=g.make('Corda • desenganxament',cat,394,426)
    for f,v in coords:
        t=o.shape_key_add(name='Tirador • %d'%f,from_mix=False)
        if f==coords[0][0]:o.data.shape_keys.use_relative=False
        t.data.foreach_set('co',v.ravel());t.interpolation='KEY_LINEAR'
    seq=o.data.shape_keys
    anim(seq,'eval_time',[(coords[0][0],0.),(coords[-1][0],seq.key_blocks[-1].frame)])

