"""Dwellings of El Poblet and the earlier frontages of the Eixample. Sizes
in metres. Street openings are cut through the outside face with plaster returns.
Upper shutters, shop grille and cantilevered balcony on the small houses refer
to the 1897 Pablo Tugas application in Sant Martí, paired with today's frontage
by Josep M Sans i Aldomà, 'De Font a Paula Font', January 2026. Exact numbers of
openings, paintwork and activity at each dwelling are interpretative."""
from assembly import *
from groves import garden_mat
from random import Random
from functools import lru_cache
iron=['34342c','232e2d','433731','3b3936','373d37']
wood=['73634a','594733','695037','485444','574734','635143','716654','4f4939','555440','5e6958','47594f','4b392e','5a5847','454937']
fig=['cbbdaa','a09882','b69983','997e61','ccb498','b3a48c','bcb199','ddd1bf','c4a486']
white=['e6d9bd','eadac2','c1b39c','d8bfa7','be9f83','ddc9ac','c1bcab']
@lru_cache(None)
def plaster(k):
    return pbr('Arrebossat del portal · '+str(k),fig[k%len(fig)],'clay_plaster',4.146+.352*k,.365,.014,.833,.947,.003)
@lru_cache(None)
def limestone(k):
    return pbr('Brancals · '+str(k),white[k%len(white)],'grey_plaster_02',1.831+.193*k,.259,.0097,.708,.571,.002)
@lru_cache(None)
def pane(k):
    c=['1d211f','222524','212323','2d2f2e','252324','2d2926','1c1b18'][k]
    m=mat('Miralls de barri   '+str(k),c,.114+.036*k,.116)
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.314
    bs.inputs['Coat Roughness'].default_value=.098
    tex=nd(nt,'ShaderNodeTexCoord',-1018,-256).outputs['Object']
    uneven=noise(nt,tex,1.259,-723,-194,2.714,.491,.118)
    b=nd(nt,'ShaderNodeBump',-322,-117)
    b.inputs['Strength'].default_value=.73;b.inputs['Distance'].default_value=.036
    edge(nt,uneven,b.inputs['Height']);edge(nt,b.outputs[0],bs.inputs['Normal'])
    return m
def plate(g,x1,x2,b,t,y,m):
    if x2-x1<.001 or t-b<.001:return
    g.panel([(x1,y,b),(x2,y,b),(x2,y,t),(x1,y,t)],m)
def shutter(g,rng,x,b,t,w,col,fine,deep):
    # A shutter leaning into the street, suspended from the top lintel.
    length=(t-b)*rng.uniform(.133,.935)
    lean=rng.choice([.013,.027,.117,.176,.313])*min(length,1.13)
    m=col if rng.random()<.78 else rng.choice(wood)
    left=x-.49*w;right=x+.49*w
    g.panel([(left,-lean,t-length),(right,-lean,t-length),(right,.032,t),(left,.032,t)],m)
    g.box((x,-lean,t-length),(w+.026,.064,.086),rng.choice(['734e34','7c6954','735e4c','5b4634']))
    if fine:
        for dx in [-.386,.382]:
            g.beam((x+w*dx,-lean-.013,t-length),(x+w*dx,.017,t),.022,.014,'5c503b')
        # Dark underside of the slats. Draw joint lines in small groups.
        if deep:
            for i in range(1,int(length/.147)):
                u=.147*i/length
                g.box((x,.017-u*(lean+.031),t-u*length),(w*.983,.021,.018),'584d40')
def rail(g,rng,x,z,width,depth,stock,edge,fine,deep):
    # Narrow treads with a dripped edge below the slab, supported by corbels.
    l=x-width*.5;r=x+width*.5
    g.box((x,-depth*.464,z-.12),(width+.099,depth*1.173,.153),edge)
    g.box((x,-depth*.518,z-.049),(width+.142,depth*1.138,.052),rng.choice(white))
    g.box((x,-depth,z+.902),(width+.033,.066,.061),stock)
    g.box((x,-depth,z+.114),(width+.017,.041,.041),stock)
    if fine:g.box((x,-depth,z+.798),(width,.031,.028),stock)
    for xx in (l,r):
        g.box((xx,-.5*depth,z+.903),(.062,depth,.062),stock)
        g.box((xx,-.498*depth,z+.114),(.034,depth,.038),stock)
        if fine:
            for i in range(1,5):
                g.box((xx,-depth*i/5,z+.49),(.033,.033,.805),stock)
            g.box((xx,-.325,z-.242),(.242,.656,.159),edge)
            g.beam((xx,-.113,z-.443),(xx,-.515,z-.281),.177,.166,edge)
    count=max(5,round(width/(.149 if fine else .287)))
    for i in range(count+1):
        xx=blend(l,r,i/count)
        dia=.049 if i in [0,count] else .022 if fine else .035
        g.box((xx,-depth,z+.45),(dia,dia,.90),stock)
        if deep and i%2:
            for h in [.207,.746]:
                g.box((xx,-depth,z+h),(.063,.056,.073),stock)
    if fine and rng.random()<.231:
        for j in range(rng.randint(1,3)):
            xx=rng.uniform(l+.18,r-.18)
            g.cyl(xx,-depth+.216,z-.031,z+.281,.127,rng.choice(['985139','a16550','824430','a2613d']),8,.173)
            g.cyl(xx,-depth+.216,z+.237,z+.281,.19,'985139',8)
            for i in range(16):
                a=i*2.396
                dx=.162*cos(a);dy=.154*sin(a);hh=.281+rng.uniform(.061,.516)
                g.panel([(xx+dx*.254,-depth+.216,z+.224),(xx+dx*1.296,-depth+.204+dy,z+hh),(xx-dy,-depth+.19+dx*.861,z+hh-.061)],garden_mat(rng.randrange(7),True))
def facade(g,ref,year,x,y,ele,ax,ay,bx,by,h,n,r,wall):
    dx=bx-ax;dy=by-ay;w=hypot(dx,dy)
    cosine=(-x*dy+y*dx)/(max(.01,w*r))
    # A lot number is only used to repeat the same elevation in later shots.
    font15=(ref=='1139306DF3813G' and n==2 and ax>-22 and bx>-22)
    if not font15 and (w<3.029 or r>326 or w>65 or r>145 and cosine<-.082 or year>=1954):return False
    if n<1 or h/n<2.1:return False
    rng=Random(str(ref)+' finestra '+str(round(ax,1))+str(round(ay,1)))
    if r>197 and rng.random()>.633:return False
    a=atan2(dy,dx);g.frame((ax,ay,ele),a)
    close=(r<192. or w<14.8 and r<218.)
    very=(r<162. and cosine>-.518) or font15
    jamb=limestone(rng.randrange(7))
    ground=plaster(rng.randrange(9))
    stone=plaster(rng.randrange(9))
    trim=rng.choice(iron)
    frame=rng.choice(wood)
    if font15:
        wall=pbr('Font 15 · llambordes rosa','b87557','brick_wall_001',2.112,.517,.007,.776,.644,.002)
        ground=plaster(4);jamb=limestone(3);frame='575342'
    # The doorway is between two piers. In a 1-2 storey workshop a larger
    # shuttered goods opening can take the space of one of the ground windows.
    count=2 if font15 else min(18,max(1,round(w/rng.uniform(2.773,3.633))))
    pitch=w/count
    fh=h/(n+.108);front=fh*1.108
    size=min(pitch*rng.uniform(.392,.513),1.737)
    shop=font15 or rng.random()<.493
    raised=font15 or rng.random()<.767
    portal=0 if font15 else rng.choice([0,count-1,count//2])
    for j in range(n):
        base=0 if j==0 else front+(j-1)*fh
        high=front if j==0 else base+fh
        m=ground if j==0 and shop else wall
        balcon=j>0 and raised and (j==1 or j<n-1 and rng.random()<.456)
        joined=(font15 or balcon and w<16.04 and rng.random()<.554)
        if j>0:
            g.box((w*.5,-.051,base-.096),(w+.057,.155,.129 if j!=1 else .196),jamb if j==1 else stone)
            if joined:rail(g,rng,.5*w,base+.083,w-.621,.864 if j==1 else .693,trim,jamb,close,very)
        for i in range(count):
            door=j==0 and i==portal
            shopfront=j==0 and (door or shop and (not font15 or i==0))
            wide=min(pitch*.793,max(1.772,size*1.512)) if shopfront else size
            if font15:wide=(2.073 if door else 1.483) if not j else 1.282
            hh=(high-base)
            bot=base+(.041 if shopfront else .076 if balcon else min(.947,hh*.236))
            top=high-hh*(.173 if j==0 else .178)
            x0=pitch*i;x1=pitch*(i+1)
            xx=(x0+x1)*.5
            l=xx-wide*.5;u=xx+wide*.5
            z0=base if j else -4.35
            plate(g,x0,l,z0,high,0,m);plate(g,u,x1,z0,high,0,m)
            plate(g,l,u,z0,bot,0,m);plate(g,l,u,top,high,0,m)
            # Local opening. Splayed reveals, shadowed glass beyond the street face.
            inset=.197 if not shopfront else .277
            for xi in [l,u]:
                g.panel([(xi,0,bot),(xi,inset,bot),(xi,inset,top),(xi,0,top)],stone)
            for e in [bot,top]:
                g.panel([(l,0,e),(u,0,e),(u,inset,e),(l,inset,e)],stone)
            plate(g,l,u,bot,top,inset,pane(rng.randrange(7)))
            g.box((xx,-.063,top+.085),(wide+.317,.229,.178),jamb)
            if j==0 or very:
                for side in [-1.,1.]:
                    x2=xx+side*(wide*.5+.074)
                    g.box((x2,-.033,.5*(bot+top)),(.149,.118,top-bot+.012),jamb)
                    if very:
                        g.box((x2,-.048,top-.033),(.24,.166,.127),jamb)
                        if j==0:
                            g.box((x2,-.072,bot+.261),(.234,.263,.552),stone)
            if not door and not balcon:g.box((xx,-.105,bot-.065),(wide+.208,.273,.139),jamb)
            if balcon and not joined:
                rail(g,rng,xx,base+.079,min(wide+.496,pitch*.917),.759 if j==1 else .602,trim,jamb,close,very)
            if very and (font15 or j==1 or j==n-1):
                g.box((xx,-.099,top+.191),(wide+.491,.296,.064),jamb)
                g.box((xx,-.088,top+.149),(.234,.227,.246),jamb)
                if font15 or j>0:
                    g.rod((xx,-.134,top+.273),(xx,-.256,top+.273),.144,jamb,12,.093)
            # Light from outside catches the mullions and divisions of a high transom.
            for hh0 in [top-.551,bot+.144]:
                g.box((xx,inset-.072,hh0),(wide,.081,.079),frame)
            g.box((xx,inset-.067,(bot+top)*.5),(.061,.11,top-bot),frame)
            if j==0 and (shopfront or door):
                if rng.random()<.647 or font15:
                    plate(g,l,u,bot,top-.511,inset-.101,frame)
                    for k in range(1,7):
                        yy=blend(l,u,k/7.)
                        g.box((yy,inset-.132,(bot+top-.512)*.5),(.035,.054,top-.511-bot),trim if k==3 else frame)
                    g.box((xx,inset-.132,bot+.267),(wide,.074,.174),trim)
                if close and shop and rng.random()<.478 and not font15:
                    d=rng.uniform(.684,1.553)
                    canvas=rng.choice(['82775b','967754','b6a789','a69677','708074','9f744e'])
                    g.beam((xx,-.114,top+.177),(xx,-d,top-.261),wide+.431,.061,canvas)
                    g.box((xx,-d,top-.352),(wide+.436,.036,.193),canvas)
                    for s in [-1.,1.]:
                        q=xx+s*wide*.561
                        g.rod((q,-.089,top-.677),(q,-d,top-.286),.031,trim,5)
            elif j==0 and close:
                for k in range(1,11):
                    g.box((blend(l,u,k/11.),-.013,(bot+top)*.5),(.026,.031,top-bot),trim)
                for z in [bot+.538,top-.439]:
                    g.box((xx,-.028,z),(wide,.032,.057),trim)
                if rng.random()<.475:plate(g,l,u,bot,top-.262,.106,frame)
            else:
                v=rng.random()
                if font15 or v<.403:
                    for side in [-1.,1.]:
                        xx0=xx+side*wide*.252
                        yaw=(rng.uniform(.092,.847) if v<.115 and not font15 else .0)*side
                        g.box((xx0+side*.249*wide*(1.-cos(yaw)),.029-abs(sin(yaw))*.25*wide,(bot+top)*.5),(.483*wide,.064,top-bot-.02),frame,yaw)
                        if very and not yaw:
                            for z in [bot+.119,top-.161,top-.877]:
                                g.box((xx0,-.027,z),(.481*wide,.047,.067),trim)
                            g.box((xx0,-.031,.5*(bot+top)),(.038,.041,top-bot),trim)
                elif v<.837:shutter(g,rng,xx,bot,top,wide,frame,close,very)
                elif close:
                    plate(g,l,l+wide*.236,bot,top,.109,rng.choice(white))
                    if v>.931:plate(g,u-wide*.354,u,bot,top,.109,rng.choice(white))
    # Stone sill blocks and stucco marks, recess under a moulded cornice.
    g.box((w*.5,-.048,-.116),(w,.142,.271),stone)
    g.box((w*.5,-.09,h-.139),(w+.11,.311,.178),stone)
    g.box((w*.5,-.172,h),(w+.192,.458,.111),jamb)
    g.box((w*.5,.023,h+.315),(w,.28,.631),wall)
    g.box((w*.5,-.018,h+.626),(w+.076,.362,.103),jamb)
    if close:
        for i in range(count+1):
            x0=.163+(w-.326)*i/count
            g.box((x0,-.092,h+.277),(.299,.291,.879),jamb)
            g.box((x0,-.121,h+.729),(.394,.368,.089),stone)
            g.box((x0,-.141,h-.29),(.24,.342,.244),stone)
        if font15:
            for i in range(18):
                g.box((.389+i*.302,-.128,h+.332),(.173,.127,.316),ground)
            for i in range(23):
                g.box((.127+(w-.254)*i/22.,-.123,h-.195),(.097,.244,.172),jamb)
        if rng.random()<.811:
            x0=rng.choice([.163,w-.168])
            g.cyl(x0,-.161,-.184,h,.071,trim,7)
            for k in range(2*int(h/fh)+1):
                z=.434+k*fh*.5
                g.cyl(x0,-.161,z,z+.087,.091,trim,7)
    g.frame()
    return True
