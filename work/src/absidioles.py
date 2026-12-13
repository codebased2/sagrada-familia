"""The seven chapel bays and their leaf cusps, outfall spouts and limestone crockets.
The apse under construction follows the successive photographs W109758732, W110930644,
SFD03834896, and SFA4478E3BD. The interpretation of unrecorded features is in the notes."""
from assembly import *
from groves import grow
from performance import play,move
def works(cat):
    from torno import contrapes
    for i,j in enumerate([-1,1]):
        offset=3*i
        ang=pi*.5-.766*j
        contrapes(cat,(j*6.441,26.67,1.84),ang,185+offset+1,209+offset,15.78,14.26,1.22,10.051,j)
        g=Geo((j*6.441,26.67,0),0)
        for k in range(7):
            g.box((0.,(k-3)*.68,1.678),(5.33,.646,.341),'Timber')
        g.make('Load spreading timbers',cat,185,216+offset)
        # The working surface is carried on a progressive timber tower. Opposite sides are offset.
        origin=(j*8.647,29.711,1.097)
        scaffold(cat,origin,0,4.791,24.782,196+offset,215+offset,246+offset,2.438,False,True)
        for k in range(10):
            g=Geo(origin,0)
            for m in (-1,1):
                for n in (-1,1):
                    g.rod((m*1.972,n*blend(1.198,1.811,k*.1),k*2.479),(m*1.972,n*blend(1.198,1.811,(k+1)*.1),k*2.479+2.537),.157,'Timber',8,.119)
                g.rod((m*1.962,-1.337,k*2.479+.21),(m*1.948,1.749,k*2.479+2.292),.076,'Timber',7)
            g.make('Fustes portants',cat,195+2*k+offset,253+offset+(9-k))
        g=Geo((j*8.647,29.711,25.89),0)
        for k in range(15):g.box((0,(k-7)*.341,-.05),(5.34+.189*sin(k),.331,.18),'Formwork')
        for m in (-1,1):
            for n in (-1,1):
                g.rod((m*1.979,n*1.861,-.12),(m*5.12,n*4.416,-23.64),.033,'Rope',5)
                g.beam((m*1.982,n*1.748,-1.878),(m*2.57,n*2.564,-.106),.162,.157,'Timber')
            g.rod((m*1.961,2.55,-.209),(m*1.961,-2.55,-.209),.161,'Timber',8)
        g.make('Hoisting stages',cat,214+offset,253+offset)
        contrapes(cat,(j*8.647,29.711,25.943),pi*.5-.908*j,221+offset,247+offset,15.225,13.943,-24.32,10.317,j)
        # Smaller sheerlegs delivered to the individual buttresses. Vary the order and outreach.
        for k in range(6):
            if (i+k)%2:continue
            r=17.33;aa=(k+1)*pi/7
            t=234+min(abs(k-2),3)*2+i
            g=Geo(aps_xy(r,aa,37.24),aa+pi/2)
            p=(j*1.512,-.462,-.153);q=(j*1.512,-.462,9.338)
            g.rod(p,q,.108,'Timber',8,.087)
            g.rod(q,(-1.296*j,1.379,.17),.021,'Rope',5)
            g.rod(q,(1.912*j,1.63,-.143),.021,'Rope',5)
            g.make('Muntant sobre el pinacle',cat,t,254+k%4)
            g=Geo(aps_xy(r,aa,37.24),aa+pi/2)
            g.beam((j*1.512,-.462,7.495),(-.716*j,-.482,9.031),.133,.165,'Timber')
            g.rod((-.716*j,-.473,8.94),(-.716*j,-.479,2.089),.031,'Rope',6)
            g.rod(q,(-.716*j,-.482,9.031),.025,'Rope',6)
            g.make('Small winch on the pinnacle',cat,t+1,253+k%4)

def ivy_rose(g,x,y,z,r,lobes=5,mat=CUT):
    # A deeply grooved leaf disc. Leave negative space through to the sky.
    for i in range(lobes):
        a=i*T/lobes+pi/2
        def petal(t):
            u=r*(.254+.55*sin(pi*t)**.684)
            v=r*.588*sin(T*t)*sin(pi/lobes)
            return (x+u*cos(a)+v*sin(a),y-.04*sin(pi*t),z+u*sin(a)-v*cos(a))
        g.pipe([petal(j/14.) for j in range(15)],min(.036,.058*r),mat,6)
        if r>.391:
            g.sphere((x+.789*r*cos(a),y-.045,z+.789*r*sin(a)),(.055,.061,.055),EARLY,6,4,.11)
    ringfv(g,x,y-.021,z,r*.183,r*.079,EARLY,13)
def tracery(c,center,theta,L,k,t):
    w=L*.785
    g=c(t+12,center,theta,drop=.071)
    for x in (-w/6,w/6):
        turned(g,x,-.413,2.521,[(0,.143),(.19,.143),(.247,.089),(2.61,.068),(2.72,.104),(2.82,.121),(2.911,.136)],CUT,9)
        g.cyl(x,-.416,5.399,5.677,.135,EARLY,8,.111)
        g.cyl(x,-.453,6.335,7.957,.072,EARLY,8)
        g.cyl(x,-.455,7.951,8.067,.113,CUT,8)
    for i in range(3):
        x=(i-1)*w/3
        for z0,z1 in [(3.21,5.741),(6.53,8.197)]:
            g.arch(x,-.451,z1-w*.043,w*.109,w*.114,EARLY,.038,.117,9)
            for s in (-1,1):
                g.arch(x+s*w*.071,-.458,z1-w*.125,w*.065,w*.087,CUT,.032,.084,9)
                g.rod((x+s*w*.119,-.456,z1-w*.163),(x+s*w*.109,-.446,z1),.033,CUT,6)
            if z0==3.21:g.box((x,-.46,3.844),(w*.32,.063,.048),'Wrought')
    g=c(t+20,center,theta,drop=.119)
    for row in range(3):
        for i in range(3-row):
            x=(i-(2-row)*.5)*w*(.309 if row==0 else .373)
            zz=8.997+row*w*.313
            radius=w*(.139 if row==0 else .184)
            ivy_rose(g,x,-.514,zz,radius,5 if row<2 else 6)
    g=c(t+28,center,theta,drop=.057)
    ivy_rose(g,0,-.558,17.593,L*.15,6)
    for sign in (-1,1):
        x=sign*L*.2173
        ivy_rose(g,x,-.493,16.395,L*.123,5)
        for side in (-1,1):
            g.cyl(x+side*L*.137,-.477,13.23,15.762,.048,CUT,8)
            g.cyl(x+side*L*.137,-.477,15.667,15.779,.093,EARLY,8)
    # Recessed canopies with colonnettes and a carved zigzag at the drip mould.
    g=c(t+32,center,theta,drop=.093)
    for s in (-1,1):
        xx=s*L*.267
        g.lancet(xx,-.473,19.58,L*.271,1.868,DARK,CUT,.064,.142,.039)
        g.lancet(xx,-.602,19.658,L*.179,1.496,'Recess',EARLY,.052,.109,.027)
        for m in (-1,1):g.cyl(xx+m*L*.105,-.677,19.62,20.874,.061,CUT,7)
        g.arch(xx,-.637,20.754,.164*L,.686,CUT,.072,.182,12)
        for jj in range(4):
            x2=xx+(jj-1.5)*L*.106
            g.rod((x2,-.622,21.671),(x2,-.761,21.438+(jj%2)*.077),.084,EARLY,6,.064)
    g=c(t+35,center,theta,drop=.064)
    for s in [-1,1]:
        xx=L*.285*s
        g.lancet(xx,-.56,22.741,L*.286,2.435,EARLY,CUT,.098,.197,.052)
        for j in (-1,1):g.cyl(xx+j*L*.081,-.65,22.703,24.592,.042,CUT,6)
    for i in range(7):
        u=L*(i/7-.419)
        g.sphere((u,-.649,25.379),(.077,.17,.113),EARLY,7,5,.078)
def fieldside(cat):
    """The lane visible under the apse, with worn verges, rubble and a limestone gate."""
    rng=Random(18928)
    # Cypresses flank the retaining wall in the 1892 and 1893 photographs.
    for i,(x,y,h) in enumerate([(-32.3,46.7,5.43),(-29.3,49.8,6.471),(-24.2,49.2,7.284),(-20.31,51.2,6.318),(-15.63,48.86,3.173),(-7.76,49.77,6.912),(-6.35,49.8,5.525),(10.77,48.23,5.467),(14.71,48.63,4.171),(21.16,47.78,4.113),(26.68,47.91,6.352),(30.1,43.43,8.781)]):
        plant=grow(cat,x,y,0.,h,4 if i not in [0,4,8] else 2,67,270,False,rng.uniform(0,T),.69,.739)
        scale=tuple(plant.scale)
        anim(plant,'scale',[(71,tuple(s*.397 for s in scale)),(186,tuple(s*.709 for s in scale)),(256,scale)])
    # Creeping verge and individual clumps on both sides of the cart ruts.
    g=Geo()
    for j in range(189):
        x=rng.uniform(-59.82,58.28)
        y=rng.choice([53.3,60.67,60.97,62.03])+rng.uniform(-.452,.579)
        if y<54 and -4.61<x<2.39:continue
        for k in range(rng.randrange(7,61)):
            u=x+rng.gauss(0,.581);v=y+rng.gauss(0,.276)
            h=rng.uniform(.084,.37)
            if k%5==0:
                g.sphere((u,v,.023),(.119,.111,.071),rng.choice(['a49076','827462','6d5e50','b3a48c']),6,3,.376)
            for i in range(3):
                x1=u+rng.uniform(-.111,.177);y1=v+rng.uniform(-.113,.195)
                g.panel([(u-.016,v,-.021),(u+.024,v+.02,.006),(x1,y1,h)],rng.choice(['777345','71603e','c4ad65','998142','9f914d','5b5834','787343']))
    g.make('Herba baixa i pedruscall',cat,67,277)
    # Rubble cart brought through the gate. Offset the axles and rear arrivals.
    for j in range(6):
        x=rng.choice([-1,1])*rng.uniform(4.1,44.13)
        y=rng.uniform(54.688,59.157)
        a=183+15*j
        role='cwalk';h=rng.uniform(1.56,1.839)
        q0=(-1 if j%2 else 1)
        move(cat,(x-q0*14,y+.316,.029),(x+q0*12,y-.07,.028),role,h,a,a+39,rng.choice(['5c4834','867358','4f423e']),costume=j%6)
    # A few torn planks, ricks, leadings and the benches of the next shift.
    for i,(x,y,ang) in enumerate([(-27.16,35.,1.13),(-17.32,42.3,.361),(29.37,42.32,-.937),(22.,40.812,.538),(16.53,45.7,.827),(30.84,20.83,2.13)]):
        g=Geo((x,y,0),ang)
        for j in range(2):
            g.box((-.483+j*1.376,0,.098),(.191,2.108,.187),'Timber')
        for k in range(23):
            g.roughblock(rng.uniform(-.327,.297),(k%5-2)*.338,.244+.105*(k//5),rng.uniform(2.55,3.891),.312,.092,.006,'Formwork',.015,rng.uniform(-.037,.025))
        g.make('Fustes per a la bastida',cat,186+i*3,249+i*5)
        if i%2==1:
            from pedrera import chisel
            chisel(cat,x+1.875,y-.317,.035,-.746,1.668,192+i*5,260+i*2,'Rough • 1','63412e',12+i,i%6)

