"""A movable timber gantry before the Great War. Windlass and site teams."""
from portal import *
from groves import grow
from milieu import handbarrow,pot,scan
CREW='05 • Naixement/04   Oficis'
BASTIDA='05 • Naixement/03   Bastides'
FORECOURT='02 • Recinte/01   Obrador'
def dresser(g,x,y,z,a,rng):
    g.frame((x,y,z),a)
    for j in (-1,1):
        for i in [-1,1]:
            g.beam((j*.449,i*.304,0),(j*.465,i*.209,.681),.086,.069,'Timber')
        g.box((j*.465,0,.668),(.117,.729,.108),'Timber')
    for i in range(3):
        g.box((0,(i-1)*.219,.775),(1.679,.213,.089),'Formwork')
    g.roughblock(-.014,.018,1.045,1.022,.517,.477,.044,rng.choice([EARLY,REL,CUT]),.036,.062)
    for j in range(6):
        s=-.55+.177*j
        g.rod((s,-.246,.836),(s+.122,-.312,.848),.017,'Wrought',6)
    g.frame()
def dais():
    # A pair of compact saw-horses and draped stone stock on both sides of the rail yard.
    rng=Random(612)
    for x,y,ang in [(36.824,26.426,.477),(40.214,30.476,.056),(42.517,-32.033,.571),(45.688,-38.563,-.173),(28.447,-32.027,1.46),(-9.245,-11.066,2.766),(17.814,-6.411,-.536)]:
        g=Geo()
        dresser(g,x,y,0,ang,rng)
        for i in range(5):
            xx=x+rng.uniform(-2.25,2.25);yy=y+rng.uniform(-2.24,2.24)
            chips(g,xx,yy,-.009,1.974,1.821,54,.091,'Rough • 0')
        for t in range(3):
            start=274+t*78+rng.randint(0,27)
            end=start+rng.randint(37,74)
            if end<321 and y<-28:continue
            p=points2(x,y,ang,(.09,-.648,.017))
            player(CREW,p,ang+pi+rng.uniform(-.25,.21),'stone' if t==1 else 'chisel',SAPPER,rng.uniform(1.624,1.789),start,end,14 if t==2 else 11)
            if rng.random()<.53:
                p=points2(x,y,ang,(-1.,.721,.02))
                player(CREW,p,ang+.375,'watch',VEST,rng.uniform(1.69,1.765),start+3,end-4,19,cap='756654')
        pot(g,x-.817,y+.804,.03,.22)
        g.make('Bancs • premsa',CREW,269,527)
    g=Geo()
    for x,y,ww,ll,a in [(43.533,28.213,4.87,3.417,.429),(31.835,-41.461,8.698,7.84,.193),(36.721,-36.655,8.171,4.08,.291),(49.721,17.945,4.447,7.937,1.743),(50.168,-10.318,5.781,4.119,1.515),(40.14,-29.306,3.832,2.173,.061),(25.244,42.147,7.337,7.161,1.915)]:
        g.frame((x,y,-.022),a)
        for j in range(3):
            xo=(j-1)*ww*.366
            g.roughblock(xo,.012,.121,.312,ll,.376,.049,'Timber',.023,.034)
        for i in range(rng.randrange(7,13)):
            dx=rng.uniform(.062,.231);h=rng.uniform(.221,.354)
            for j in range(rng.randint(2,6)):
                if j*1.01>ll:break
                g.roughblock(dx+rng.uniform(-.137,.168),(.5+j)*1.097-ll*.5,.351+i*.156,ww*rng.uniform(.764,1.025),1.062,.162,.022,'Formwork' if (j+i)%6 else 'Timber',.017,rng.uniform(-.028,.026))
        for side in [-1,1]:
            for j in (-1,0,1):
                xx=side*(ww*.5+.29);yy=j*.37*ll
                g.rod((xx,yy,0),(xx+.131*side,yy+.011,rng.uniform(1.871,2.797)),.094,'Timber',8)
        g.frame()
        mound(g,x+.194*ww,y-ll*.5-.245,ww*.812,1.738,.942,a,'Site soil')
    g.make('Magatzem de fusta',FORECOURT,265,527)
    # Dressed voussoirs, chippings, chips and timber outriggers spoil the regular earth ramps.
    g=Geo()
    for x,y in [(44.035,-17.24),(44.148,-6.16),(43.871,5.984),(42.94,15.824),(41.284,22.429),(44.193,27.964),(43.86,-23.501)]:
        for k in range(3):
            xx=x+rng.uniform(-.447,.484);yy=y+rng.uniform(-.37,.39)
            m=rng.choice([EARLY,CUT,REL])
            g.roughblock(xx,yy,.185+.381*k,.751,.414,.394,.033,m,.024,rng.uniform(-.098,.092))
            for sign in [-1,1]:g.roughblock(xx+.207*sign,yy,.023+.381*k,.112,.625,.061,.016,'Timber',.016,.036)
        mound(g,x-.144,y-.357,1.377,.937,.24,.35,rng.choice(['Loam','Cut','Quarry floor']))
        chips(g,x,y,.001,2.421,2.019,131,.092,'Rough • 1')
        if y>6:handbarrow(g,x+.616,y+1.317,.029,.361)
    g.make('Adovelles',FORECOURT,270,523)
    # White stone in shallow slings on the flat-bedded trestle.
    for t in range(9):
        x=rng.uniform(27.29,44.217);y=rng.choice([-1,1])*rng.uniform(22.,35.6)
        scan('stone_01',FORECOURT,(x,y,-.075),rng.random()*T,w=rng.uniform(1.261,3.101),f1=268,f2=527)
    for j in range(33):
        a=rng.uniform(0.,T);x=rng.choice([-46.47,49.77])+rng.uniform(-2.,1.34)
        y=rng.uniform(-38.,39.)
        if abs(y)<19 and x>0:continue
        grow(FORECOURT,x,y,-.307,rng.uniform(.886,2.932),rng.choice([0,2,3,3]),270,527,False,a)
    for x,y,w,d,h,a in [(25.044,38.269,7.835,6.136,3.124,pi*.618),(37.147,-47.472,19.861,7.974,4.084,.042),(44.832,37.044,8.421,5.179,3.272,pi*1.998)]:
        shed(FORECOURT,x,y,w,d,h,294+round(w),527,a)
def capstan(g,center,rot):
    g.frame(center,rot)
    # Pine cheeks, levers, windlass, pawl and ratchet. Loaded rope runs through the iron sheave.
    for s in [-1,1]:
        y=s*.339
        g.beam((-.461,y,.035),(-.047,y,.829),.166,.141,'Timber')
        g.beam((.436,y,.028),(.046,y,.836),.151,.139,'Timber')
        g.box((0,y,.815),(.31,.197,.29),'Timber')
        g.box((0,y,.874),(.328,.211,.076),'Wrought')
        g.box((0,y,.094),(1.179,.191,.154),'Timber')
    for x in [-.438,.439]:
        g.box((x,0,.112),(.105,.837,.134),'Formwork')
    g.rod((0,-.641,.809),(0,.737,.809),.053,'Wrought',9)
    g.rod((0,-.286,.809),(0,.287,.809),.224,'Timber',14)
    g.rod((0,-.218,.809),(0,.138,.809),.242,'Rope',17)
    g.rod((0,-.519,.809),(0,-.446,.809),.229,'Wrought',15)
    g.rod((0,-.622,.809),(.215,-.634,.498),.041,'Steel',7)
    g.rod((.215,-.63,.498),(.215,-.886,.498),.044,'Timber',9)
    for j in range(18):
        a=j*T/18
        g.rod((.202*cos(a),-.484,.809+.202*sin(a)),(.253*cos(a-.04),-.484,.809+.253*sin(a-.04)),.039,'Wrought',6)
    g.frame()
def labor(cat,code,k,j,x,y,rx,ry,rot,za,ze,a,b,modern):
    if b-a<4:return
    if k==0 and j==3 and code=='N':return
    rng=Random(3662+17*j+k)
    # Leave the narrow spaces between the pairs of belfries free of ledgers.
    near=k==0
    angles=[-2*pi/3,-pi/2,-5*pi/6] if k in (0,2) else [-pi/3,-pi/2,-pi/6]
    if not near:rng.shuffle(angles)
    count=2 if near or rng.random()<.77 else 1
    g=Geo()
    for it,theta in enumerate(angles[:count+1]):
        z=za+.051+(ze-za)*.482*((j+it)%2)
        ct=cos(theta);st=sin(theta)
        inward=rot+theta-pi/2
        def pt(dx,dy,dz):
            u=(rx-.127)*ct+(dx*st+dy*ct);v=(ry-.127)*st+(-dx*ct+dy*st)
            return points2(x,y,rot,(u,v,z+dz))
        if it==count:
            p=pt(.12,.06,0)
            if j%2==0 and not modern:capstan(g,p,inward)
            else:
                g.frame(p,inward)
                for u in range(3):
                    g.roughblock((u%2-.5)*.416,-.013,.169+.332*(u//2),.403,.386,.329,.023,CUT,.015,.012*(u-1))
                g.frame()
            continue
        role=['tend','stone','chisel','guide','tend','watch'][(j*3+it+k)%6]
        who=rng.choice([WORK,WOMAN]) if modern else rng.choice([VEST,SAPPER,SAPPER,VEST])
        p=pt(-.174,.074,.012)
        t=a+1+rng.randint(0,2);end=b-rng.randint(0,2)
        if end<=t:continue
        if role in ['tend','chisel','stone']:
            g.frame(pt(-.056,-.353,-.015),inward)
            for l in range(2):
                g.box((0,-.03,.136+.273*l),(.611,.398,.266),CUT if l==0 else EARLY)
            if not modern:
                g.rod((-.274,-.234,.565),(.185,-.303,.635),.015,'Wrought',7)
                g.cyl(.247,-.064,.54,.784,.078,'Timber',8)
                g.box((.228,-.064,.748),(.228,.073,.082),'Steel')
            g.frame()
        if code=='N' and (k==0 or j%2==0) and j>0:
            from performance import play
            which='cduckcycle' if role in ('tend','chisel','stone') else 'csightcycle'
            play(cat,p,inward+.033,which,rng.uniform(1.61,1.768),t,end,0,24 if j%2 else 32,True,cap=rng.choice(['635243','5d4a3b','6c675d','42362b']),costume=(j+k+it)%5)
        else:player(cat,p,inward+.166+rng.uniform(-.29,.371),role,who,rng.uniform(1.598,1.766),t,end,rng.choice([11,17]),cap='715441' if who==VEST and j%2 else None)
        # Small loads waiting for hand-setting, mortar pails and a coil on the upper floor.
        g.frame(pt(rng.uniform(.444,.671),.066,0),inward)
        g.cyl(0,0,.0,.34,.132,'Formwork' if not modern else 'Steel',10,.166)
        g.hoop(0,0,.311,.162,.016,'Wrought',10,5)
        g.hoop(0,0,.072,.139,.016,'Wrought',10,5)
        g.cyl(0,0,.339,.343,.14,'Mortar',10)
        g.pipe([(.153*cos(w),.01,.304+.181*sin(w)) for w in [pi*i/10 for i in range(11)]],.008,'Wrought',4)
        if not modern and j%2:
            for t in range(3):g.hoop(.402,.0,.029+t*.037,.167+t*.018,.018,'Rope',13,5)
        g.frame()
    if g.f:g.make('Galledes i eines',cat,a+1,b)


def upper():
    # Historical work photos (AFCEC_AG_2457, 2562, Ibérica March 1917) show
    # a slender flat travelling bridge level with the top construction floor.
    from pescant import moving,height
    moving(BASTIDA)
    from lliurament import fall
    fall(BASTIDA,CREW)
    rr=Random(556)
    for level0,a,b,width in [
        (43.36,381,393,17.163),(48.78,393,418,17.806),
        (55.781,418,424,17.382),(60.12,424,429,16.813),(65.041,429,436,16.665),(70.462,436,446,16.886),
        (75.891,446,458,9.434),(81.371,458,479,9.432),(86.864,479,492,9.432),
        (92.26,492,502,9.432),(97.781,502,509,9.432),(103.181,509,514,9.432)]:
        # The traveller, slings and banksmen stay together through the rise.
        m='Timber';r='Rope';z=5.123
        rider=empty('Cota de maniobra',BASTIDA)
        anim(rider,'location',[(f,(0,0,height(f)-level0)) for f in range(a-2,b+2)])
        # Combination of a wheel on the runway and a load slung outside the profile.
        if a==393:
            from llevant import landing
            landing(BASTIDA,CREW)
            continue
        if a<418:
            carriage=empty('Galera • rail',BASTIDA);carriage.parent=rider
            x0=36.95 if b<440 else 36.006 if b<478 else 35.414
            ys=-width*.813;yf=-width*.364
            if a%2==0:ys*=.641
            if a==393:ys,yf=-16.166,-13.971
            elif a%3==0:ys,yf=-ys,-yf
            anim(carriage,'location',[(a-1,(x0,ys,level0+z)),(a+(b-a)*.428,(x0,ys,level0+z)),(b-1,(x0,yf,level0+z))],'BEZIER')
            g=Geo()
            for side in [-1,1]:
                g.box((-1.435,side*.446,.395),(6.366,.168,.161),m)
                for x in [33.52-x0-1.507,33.52-x0+1.508]:
                    g.rod((x-.169,.446*side,.673),(x+.183,.446*side,.673),.159,'Wrought',12)
                g.rod((1.641,.115*side,.394),(1.672,-.097*side,-.092),.042,'Wrought',6)
            g.rod((1.639,-.19,.067),(1.639,.19,.067),.164,'Wrought',12)
            g.rod((-.712,0,.519),(1.639,0,.221),.028,r,5)
            g.rod((-3.925,0,.472),(-3.74,0,1.449),.077,m,7)
            g.rod((-3.74,0,1.424),(1.639,0,.369),.023,r,5)
            g.make('Corriola',BASTIDA,a,b,parent=carriage)
            g=Geo()
            for s in [-1,1]:g.rod((1.644+.106*s,0,0),(1.644+.057*s,0,-1.),.019,r,6)
            line=g.make('Cordes • doble',BASTIDA,a,b,parent=carriage)
            g=Geo()
            g.rod((0,-.114,0),(0,.112,0),.107,'Wrought',12)
            g.rod((0,0,0),(0,0,-.252),.037,'Wrought',7)
            for s in [-1,1]:
                for t in (-1,1):
                    g.rod((0,0,-.217),(.367*s,.466*t,-1.19),.023,r,7)
                g.box((s*.354,0,-1.211),(.117,1.114,.103),'Timber')
                g.roughblock(s*.254,0,-.891,.481,.932,.523,.047,rr.choice([REL,EARLY,CUT]),.038,-.005*s)
            load=g.make('Adovelles • elevació',BASTIDA,a,b,parent=carriage)
            loc=[];length=[];rot=[]
            for f in range(a-1,b+2):
                t=(f-a)/(b-a-1)
                start=min(level0*.257,(b-a)*1.01) if a%3 else 9.378
                lineheight=.778+start*(1.-ease((t+.033)/.616))+2.917*ease((t-.687)*3.209)
                if a==393:lineheight=prop(f,[(392,15.8),(395,9.66),(397,4.2),(398,2.646),(399,1.637),(400,1.451),(401,1.95),(402,2.481),(403,2.518)])
                length.append((f,lineheight))
                loc.append((f,(1.644,.0,-lineheight)))
                rot.append((f,(-.044*sin(6.27*t),.071*cos(6.19*t),.529*sin(t*4.35)+.074*sin(13*t))))
            anim(load,'location',loc);anim(load,'rotation_euler',rot);anim(line,'scale',length,index=2)
        for x1 in [-1,1]:
            p=(33.52-1.487,-.993*x1,level0+.333)
            from performance import play
            if x1==1:
                person,_=play(CREW,p,1.87,'csightcycle',rr.uniform(1.622,1.792),a,b,a-3,14,True,cap='675946',parent=rider,costume=4)
                anim(person,'location',[(a,tuple(p)),(a+(b-a)*.37,(32.046,-.923,level0+.339)),(b-1,(32.442,-1.227,level0+.34))])
                anim(person,'rotation_euler',[(a,1.77),(a+.487*(b-a),.949),(b,2.321)],index=2)
            elif b-a>7:
                person,_=play(CREW,(32.294,.551,level0+.338),.267,'cduckcycle',rr.uniform(1.653,1.752),a+2,b,a+1,15,True,cap='635041',parent=rider,costume=3)
                g=Geo();g.box((32.447,.119,level0+.471),(.467,.41,.262),'Formwork')
                g.cyl(32.327,.114,level0+.622,level0+.954,.137,'Timber',7,.113)
                g.make('Falca • corretgera',CREW,a,b,parent=rider)
        if b<=448:
            start=(35.022,-8.718,level0+.338);end=(35.022,-5.086,level0+.338)
            transit(CREW,start,end,a+1,b,VEST,1.721,'walk',period=9,cap='515044',parent=rider)
    # Lighter lower falsework, retained through the setting of the Faith sculptures.
    scaffold(BASTIDA,(41.281,11.49,.618),pi/2,8.697,21.531,469,492,521,2.596,False,True)
    scaffold(BASTIDA,(40.864,-.054,.749),pi/2,9.223,52.542,472,511,522,2.583,False,True)
def patina():
    # Subtle dye changes keep the historical labour crews from sharing identical tunics.
    for name in [VEST,SAPPER,'man-in-black-suit','man-in-gray-suit','tailor-character']:
        textile=D.materials.get('Textile • '+name)
        if not textile:continue
        nt=textile.node_tree
        p=nt.nodes.get('Principled BSDF')
        sock=p.inputs['Base Color']
        if not sock.is_linked:continue
        src=sock.links[0].from_socket
        id=nd(nt,'ShaderNodeObjectInfo',-1013,734).outputs['Random']
        row=['aca18a','b2a395','978a76','c9c1bb','e7dfc3','867c76','919398','e2b086','9c8668','80715c']
        tint=ramp(nt,id,[(k/len(row),tone) for k,tone in enumerate(row)],-782,727)
        dye=mix(nt,src,tint,'MULTIPLY',.72 if name!='man-in-black-suit' else .96,-194,668)
        edge(nt,dye,sock)
def workforce():
    dais()
    upper()
    patina()
