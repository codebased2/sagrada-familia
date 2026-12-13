from stone import *
def ladder(g,x,y,z,h,a,width=.55):
    foot=[V((x+side*width/2,y,z)) for side in (-1,1)]
    vec=V((0,-h*sin(a),h*cos(a)))
    for p in foot:g.rod(p,p+vec,.046,'Timber',7)
    n=int(h/.32)
    for i in range(1,n+1):g.rod(foot[0]+vec*(i/n),foot[1]+vec*(i/n),.026,'Formwork',7)
def rail(g,a,b,r=.05,metal=False):
    g.rod(a,b,r,'Steel' if metal else 'Timber',6)
def scaffold(cat,origin,rotation,L,H,t0,t1,until,deck=2.3,modern=False,staff=False,high=True):
    # Every lift has staggered poles, transoms, decks, braces and a time on / time struck.
    rng=Random(178+round(origin[0]*103)+round(origin[1]*117))
    count=max(1,round(H/deck));span=max(1,round(L/(2.68 if modern else 3.32)))
    d=L/span;h=H/count;th=.036 if modern else .071;dp=1.39 if modern else 1.644
    xs=[-L/2+i*d+rng.uniform(-.046,.046) for i in range(span+1)]
    col='Steel' if modern else 'Timber'
    for k in range(count):
        z=k*h;zz=z+h;g=Geo(origin,rotation)
        a=round(blend(t0,t1,k/count));b=max(a+3,round(until+1.6*(count-1-k))) if until is not None else 1441
        up=Geo(origin,rotation)
        support=Geo(origin,rotation)
        for i,x in enumerate(xs):
            for s in (-1,1):
                y=s*dp/2
                up.rod((x,y,z-.035),(x+.016*sin(i),y+.015*cos(i),zz+(.91 if modern else .61)),th,col,7)
                if high:
                    g.cyl(x,y,zz-.142,zz+.07,th*1.35,'Steel' if modern else 'Rope',7)
            support.rod((x,-dp*.69,zz-.15),(x,dp*.74,zz-.15),th*1.29,col,7)
            if i>=span:continue
            end=xs[i+1]
            if k==0 and not modern:up.box((x,0,z+.034),(.249,2.2,.142),'Timber')
            if (i+k)%2==0 or modern:
                support.rod((x,-dp*.522,z+.05),(end,-dp*.522,zz-.147),th*.76,col,7)
            if (i+k)%2 or modern:
                support.rod((end,-dp*.548,z+.05),(x,-dp*.548,zz-.14),th*.695,col,7)
            if (i+k)%2 or modern or k==count-1:
                if high:
                    for j in range(5):g.box(((x+end)/2,(j-2)*dp*.167,zz+.019*rng.random()),(end-x+.14,dp*.156,.085),'Formwork' if not modern else 'Steel')
                else:g.box(((x+end)/2,0,zz),(end-x+.14,dp*.87,.061),'Formwork' if not modern else 'Steel')
            if i%4==k%4 and high:ladder(g,x+.48,dp*.2,z+.03,h*1.034,.146)
        for s in (-1,1):
            support.rod((xs[0]-.32,s*dp*.5,zz-.124),(xs[-1]+.47,s*dp*.5,zz-.124),th*.96,col,7)
        if modern:
            for add in [.48,.945]:g.rod((xs[0],-dp*.52,zz+add),(xs[-1],-dp*.52,zz+add),th*.79,col,6)
            g.box((0,-dp*.519,zz+.102),(L,.038,.27),'Yellow' if k%4==0 else 'Steel')
        elif k%2==0:g.rod((xs[0],-dp*.53,zz+.61),(xs[-1],-dp*.53,zz+.61),.038,'Timber',6)
        up.make('Muntants • %02d'%(k+1),cat,a-2,b+2)
        support.make('Riostes • %02d'%(k+1),cat,a-1,b+1)
        g.make(('Tube and coupler' if modern else 'Timber')+' • lift %02d'%(k+1),cat,a,b)
        if staff and (k%2==0 or k==count-1) and b>a+5:
            for j in range(min(4,1+int(L/14))):
                i=min(span-1,round((span-1)*rng.random()))
                if i+k==0 or ((i+k)%2==0 and not(modern or k==count-1)):continue
                pos=g.local((xs[i]+d*.64,.11,zz+.049))
                name=rng.choice([WORK,WOMAN,'oil-rig-worker']) if modern else rng.choice([VEST,VEST,SAPPER])
                role=rng.choice(['tend','chisel','stone','watch'])
                st=a+2+rng.randint(0,2);en=min(b,st+max(12,round((t1-t0)/count*2.6)))
                if en<=st:continue
                player(cat,pos,rotation+pi+rng.uniform(-.59,.57),role,name,rng.uniform(1.59,1.815),st,en,rng.choice([11,16,21,25]),0)
def derrick(cat,x,y,z,L,H,a,b,az,span,metal=False,period=24,lo=-7,hi=2,tag='Gin'):
    # Rope-operated derrick. Main post and guy stays remain fixed as the jib slews.
    g=Geo((x,y,z));col='Wrought' if metal else 'Timber';rope='Cable' if metal else 'Rope'
    g.box((0,0,.18),(2.56,2.83,.32),'Timber')
    g.cyl(0,0,0,H,.245,col,12,.167)
    for s in (-1,1):
        g.beam((s*1.15,-1.02,.36),(0,0,2.96),.19,.19,col)
        g.beam((s*1.15,1.09,.36),(0,0,2.96),.19,.19,col)
    for t in circle(3,az+pi*.85):
        p=polar(0,0,.11,H*.62,t);g.rod((0,0,H-.11),p,.023,rope,6);g.box(p,(.61,.69,.52),DARK)
    for k in (1.26,H*.58,H-.36):g.cyl(0,0,k-.1,k+.115,.26,'Wrought',10)
    g.make(tag+' • mast and stays',cat,a,b)
    axis=empty(tag+' • spindle',cat,(x,y,z))
    keys=[]
    for i in range(0,b-a+4,3):keys.append((a+i,az+span*cos(T*i/period)))
    lastgin=tag=='Grúa de fusta' and b==189 and x>19 and y<4. # fixed foot on the builder's apron
    if tag!='Horse gin' and not lastgin:anim(axis,'rotation_euler',keys,index=2)
    g=Geo()
    if tag=='Horse gin':
        from envellit import oak
        # Put the timber's long grain onto the local span before tilting it up.
        for j,(x0,z0,w,d) in enumerate([(-.57,.88,.245,.265),(0.,H*.52,.163,.208)]):
            m=oak(0,-1+j)
            span=hypot(L-x0,H*.69-z0)
            q=Geo()
            q.roughblock(.5*span,0,0,span,w,d,.013,m,.0041)
            for k in (.144,.618,span-.161):
                q.box((k,0.,0.),(.061,w+.015,d+.014),'Wrought')
                q.rod((k,-.5*w-.028,0.),(k,.5*w+.029,0.),.033,'Wrought',8)
            beam=q.make('Mènsula • roure',cat,a,b,parent=axis,bevel=.004)
            beam.location=(x0,0,z0)
            beam.rotation_euler.y=-atan2(H*.69-z0,L-x0)
    else:
        g.beam((-.57,0,.88),(L,0,H*.69),.245,.265,col)
        g.beam((0,0,H*.52),(L,0,H*.69),.163,.208,col)
    for i in (-1,1):g.rod((0,0,H-.127),(L,.09*i,H*.69),.032,rope,6)
    g.rod((L,-.16,H*.69),(L,.16,H*.69),.173,'Wrought',14)
    g.rod((0,0,.9),(0,0,H-.2),.024,rope,6)
    g.rod((0,0,H-.189),(L,0,H*.69+.156),.024,rope,6)
    g.rod((.19,-.46,1.01),(.19,.46,1.01),.317,'Timber',13)
    for s in (-1,1):
        g.rod((.19,.46*s,1.01),(.19,.56*s,1.01),.428,'Wrought',12)
        g.beam((.19,.56*s,1.01),(.49,.56*s,1.38),.062,.07,'Steel')
    g.make(tag+' • hoisting jib',cat,a,b,parent=axis)
    g=Geo()
    for s in (-1,1):g.cyl(0,s*.045,-1,0,.017,rope,6)
    lines=g.make(tag+' • fall',cat,a,b,parent=axis)
    lines.location=(L,0,H*.69)
    if lastgin:
        from moll import balance
        return balance(cat,axis,lines,x,y,z,L,H,a,b,az,span,period,lo,hi)
    if tag=='Horse gin':
        from gir import quay
        return quay(cat,axis,lines,x,y,z,L,H,a,b)
    g=Geo();g.sphere((0,0,.19),(.112,.095,.214),'Wrought',9,4)
    for s in (-1,1):
        for j in (-1,1):g.rod((0,0,.13),(s*.37,j*.32,-.708),.018,rope,5)
        g.box((s*.37,0,-.721),(.07,.691,.059),'Timber')
    g.roughblock(0,0,-.441,1.01,.62,.514,.025,'Rough • 2',.007)
    load=g.make(tag+' • basket',cat,a,b,parent=axis)
    travel=[];cab=[]
    for i in range(0,b-a+3,2):
        h=blend(lo,hi,(.5-.5*cos(T*(i/period+.14))))-z
        h=min(h,H*.69-.52)
        travel.append((a+i,(L,0,h)))
        cab.append((a+i,H*.69-h))
    anim(load,'location',travel);anim(lines,'scale',cab,index=2)
def cart(cat,a,b,p,q,year=1895,scale=1,rails=True):
    length=(V(q)-V(p)).length
    root=empty('Narrow gauge • dolly',cat)
    angle=atan2(q[1]-p[1],q[0]-p[0]);root.rotation_euler.z=angle
    root.scale=(scale,)*3
    if rails:
        g=Geo(p,angle)
        for i in range(int(length/.67)+1):g.box((.67*i,0,.049),(.135,1.16,.091),'Timber')
        for side in (-1,1):
            g.box((length*.5,side*.402,.128),(length,.045,.078),'Wrought')
            g.box((length*.5,side*.402,.173),(length,.052,.026),'Steel')
        g.make('Narrow-gauge rail • workshop to site',cat,fr_const(year),575)
    g=Geo();g.box((0,0,.488),(1.585,1.028,.168),'Timber')
    for i in range(5):g.box((0,(i-2)*.22,.598),(1.87,.206,.096),'Formwork')
    for j in (-1,1):
        g.box((0,.516*j,.456),(1.63,.052,.114),'Wrought')
        g.rod((-.71,.46*j,.535),(-1.581,.46*j,1.068),.054,'Timber',9)
    g.rod((-1.59,.51,1.07),(-1.59,-.51,1.07),.053,'Timber',9)
    for j in range(2):g.roughblock((j-.5)*.72,0,.867,.69,.884,.44,.018,'Rough • 2' if j else 'Rough • 1',.01)
    g.make('Dressed stone • bogie',cat,a,b,parent=root)
    for x in [-.53,.53]:
        g=Geo()
        for y in [-.40,.40]:
            g.rod((0,y-.046,0),(0,y+.046,0),.173,'Wrought',18)
            g.rod((0,y-.056,0),(0,y+.056,0),.074,'Steel',10)
            for t in circle(5):g.rod((cos(t)*.115,y-.054,sin(t)*.115),(cos(t)*.115,y+.054,sin(t)*.115),.027,'Recess',6)
        g.rod((0,-.53,0),(0,.53,0),.053,'Steel',9)
        w=g.make('Cast iron • axle',cat,a,b,parent=root);w.location=(x,0,.358)
        anim(w,'rotation_euler',[(a,0),(b,length/.173)],index=1)
    anim(root,'location',[(a,p),(b,q)])
def fr_const(year):return 270+round((year-1893)*4.38)
def shed(cat,x,y,w,d,h,a,b,rot=0,workshop=True):
    g=Geo((x,y,0),rot)
    base='Ochre'
    if (a<527 or (a>=570 and w>9.)) and b>269:
        from teulades import roof
        base=roof(g,w,d,h,x,y,rot,workshop)
    else:
        g.box((0,d/2,h/2),(w,.26,h),'Ochre')
        for side in (-1,1):
            g.box((w/2*side,0,h/2),(.19,d,h),'Terracotta')
            g.panel([(side*w/2,-d/2,h),(side*w/2,d/2,h),(side*w/2,0,h+1.32)],'Ochre')
            g.beam((0,0,h+1.42),(0,side*(d*.5+.46),h),w+.75,.19,'Terracotta')
            tile=['984931','8a4937','964d31','a45b3e','914b33','965033','a65431','9b5437']
            rng=Random(int(abs(x*1463+y*719)))
            N=ceil((w+.71)/.212);K=ceil((d*.5+.55)/.512)
            for j in range(N):
                xx=-w/2-.283+j*.212
                for k in range(K):
                    q1=k/K;q2=(k+1)/K
                    g.rod((xx,q1*side*(d*.5+.458),h+1.558-q1*1.382),(xx,q2*side*(d*.5+.46),h+1.558-q2*1.382),.079,rng.choice(tile),6,.091)
            if side>0:
                g.cyl(w*.203,-d*.137,h+.316,h+2.443,.194,'Terracotta',10,.179)
                g.cyl(w*.203,-d*.137,h+2.41,h+2.603,.235,'Terracotta',10)
                g.cyl(w*.203,-d*.137,h+2.598,h+2.608,.151,'Recess',10)
            g.rod((-.5*w-.4,0,h+1.51),(.5*w+.4,0,h+1.51),.157,'9c4e36',9)
    for j in range(7):
        xx=(j/6-.5)*w
        g.box((xx,-d/2,h/2),(.177,.23,h),'Timber')
        if j<6 and not (workshop and j in [2,3]):
            g.box((xx+w/12,-d/2,h/2),(w/6,.213,h),base)
            g.box((xx+w/12,-d/2-.127,h*.58),(w*.092,.13,h*.38),'Glass')
            for c in (-1,0,1):g.box((xx+w/12+w*.042*c,-d/2-.195,h*.58),(.059,.056,h*.39),'Formwork')
            g.box((xx+w/12,-d/2-.195,h*.58),(w*.088,.064,.062),'Formwork')
    for j in range(17):
        g.roughblock(R.uniform(-w*.5,w*.5),R.uniform(-d*.51,-d*.5-1.3),.24,R.uniform(.4,1.3),R.uniform(.41,.84),.46,.026,'Rough • 2',.004)
    g.make('Stone yard • tiled shelter',cat,a,b)
def benches(cat,x,y,a,b,angle=0):
    g=Geo((x,y,0),angle)
    for i in (-1,1):
        for s in (-1,1):g.beam((i*.831,s*.384,0),(i*.794,s*.19,.761),.113,.101,'Timber')
        g.box((i*.81,0,.721),(.168,1.08,.139),'Timber')
    g.box((0,0,.848),(2.21,.93,.124),'Formwork')
    g.roughblock(-.23,0,1.135,1.16,.719,.45,.023,'Rough • 1',.008)
    for j in range(4):g.rod((.51+j*.115,-.35,.924),(.506+j*.11,.059,.934),.023,'Wrought',7)
    g.make('Chisel bench • cutting yard',cat,a,b)
    player(cat,g.local((-.086,.691,0)),angle,'chisel',SAPPER,1.735,a,b,19)

