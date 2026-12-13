"""Passion lower portals and the building site seen from Carrer de Sardenya.
SF930D65357 (1960), SF41BC16472 (1965), SF9C0B55A9C (1970),
SF4BD96D82E (1972). Raking portico, tympanum and bronze are separate."""
from portal import *
from envellit import oak,lime_rind
from farga import patinated
from performance import play,move
from random import Random

def paret(c,base,rot,frame):
    rng=Random(22687)
    white=lime_rind('Calcària · 1960','c4ab8c',.71,.94)
    warm=lime_rind('Calcària · reble','af9374',.791,1.091)
    cool=lime_rind('Calcària · llinda','bcaa94',.81,.884)
    stock=[white,white,white,cool,PAS,PAS,HNY,HNY,warm]
    mortar=pbr('Junta · Sardenya','95836d','grey_plaster_02',2.131,.51,.013,.856,.791,.003)
    rng2=Random(197412)
    # Independent north and south abutments, clear inner port before the lintel.
    # A thick curved wall around the spring of each shaft with a rebate on both faces.
    for s in [-1,1]:
        k=2 if s<0 else 1
        for j in range(62):
            z=.056+j*.395;z1=z+.395
            nom=lift('P',k,z1)
            start=3.413 if z<7.16 else (3.182 if z<15.61 else 4.196)
            stop=17.523-4.317*ease((z-13.)/10.)
            # Two positions for the outer doors, plus narrow working openings above them.
            holes=[(9.149,13.621)] if z<6.789 else [(10.91,11.769)] if 9.35<z<12.72 or 16.31<z<19.08 else []
            if 11.117<z<14.18:holes=[(5.001,5.869)]+holes
            spans=[];prev=start
            for u,v in sorted(holes):
                if u>prev:spans.append((prev,min(u,stop)))
                prev=v
            if prev<stop:spans.append((prev,stop))
            for i,(x0,x1) in enumerate(spans):
                def depth(x):
                    # The upper wall retreats slightly, leaving the two leading edges
                    # of the adjoining bell towers proud of the wall.
                    return 4.024+.661*max(0.,1.-abs(x-7.511)/3.663)+.348*max(0.,1.-abs(x-14.91)/2.671)-1.941*ease((z-14.1)/10.78)
                u=x0
                while u<x1-.003:
                    v=min(x1,u+(rng.uniform(.492,1.104) if u==x0 and j%2 else rng.uniform(.861,1.573)))
                    if x1-v<.378:v=x1
                    f=nom+.067*(u-12.)+.432*sin(4.718*j+.921*i+u*.637+.465*s)
                    if z<7.:
                        from bell import shore
                        f=max(f,shore(-s*(u+v)*.5+1.,z)+.278*sin(7.14*u))
                    g=c(f,base,rot,drop=.073)
                    a,b=depth(u),depth(v)
                    m=rng.choice(stock);off=rng.uniform(-.018,.015)
                    # Retained masonry bed and a slightly projecting chisel-dressed stone.
                    g.prism([(s*u,1.051,z),(s*v,1.051,z),(s*v,.061-b,z),(s*u,.061-a,z)],(0.,0.,.391),mortar)
                    # The end of the masonry bed is visible between the lower piers.
                    # Return dressed blocks around the jamb with staggered bond.
                    if abs(u-x0)<.004:
                        distance=1.015+a
                        length=distance/5.
                        for ib in range(5):
                            left=ib*length+.213*(j%2) if ib else .0
                            right=(ib+1)*length+.213*(j%2) if ib<4 else distance
                            y0=-a+.5*(left+right)
                            sideblock=c(f+.271*ib,base,rot,drop=.062)
                            sideblock.roughblock(s*(u-.046),y0,z+.197,.141,right-left-.011,.382,.013,rng2.choice(stock),.007)
                        g=c(f,base,rot,drop=.073)
                    if x1-v<.017:
                        for ib in range(5):
                            ww=(1.01+b)/5.
                            g.roughblock(s*(v+.051),-b+(ib+.5)*ww,z+.197,.156,ww-.014,.379,.009,rng2.choice(stock),.007)
                    if j<41:
                        g.roughblock(s*(u+v)*.5,.291-(a+b)*.221,z+.388,v-u-.027,(a+b)*.5+.494,.063,.009,rng2.choice(stock),.004)
                    xx=V((s*(u+.0065),-a+off,z+.0046));yy=V((s*(v-.0065),-b+off,z+.0046))
                    g.prism([xx,yy,yy+V((0,.447,0)),xx+V((0,.447,0))],(0,0,.384),m)
                    if (j+i)%8==4 and rng.random()<.36:
                        p=xx.lerp(yy,.418)
                        g.box((p.x,p.y-.011,p.z+.18),(.076,.014,.067),'Recess')
                    u=v
        # Lightweight timber stop and approach ribs in front of the lateral entrances.
        for x in [11.377]:
            for side in [-1,1]:
                for j in range(14):
                    z=.082+j*.439
                    g=c(lift('P',k,z+.37)+1.007,base,rot)
                    g.roughblock(s*x+side*2.416,-4.541,z+.214,.547,1.674,.433,.012,rng.choice(stock),.006)
            for j in range(15):
                def p(t):
                    a=t/15*pi
                    return (s*x-2.45*cos(a),-4.517,6.142+.887*sin(a))
                g=c(623.344+(7-abs(7-j))*.637+.817*s,base,rot)
                g.beam(p(j),p(j+1),1.764,.668,cool)
            # Vertical stone reveals with very dark glazing at the intermediate level.
            for h in (9.334,16.154):
                x0=s*11.344;z=h
                g=c(lift('P',k,z+2.258)+2.035,base,rot,drop=.107)
                g.box((x0,-2.117,h+1.44),(1.052,.104,3.287),'Recess')
                for side in (-1,1):
                    g.beam((x0+.498*side,-4.132,h-.023),(x0+.498*side,-4.133,h+2.697),.156,.337,white)
                    g.beam((x0+.498*side,-4.133,h+2.677),(x0,-4.128,h+3.136),.174,.377,cool)
                g.box((x0,-4.115,z-.104),(1.118,.464,.169),cool)
    # Clear centre. The framing is put up first, with a vertical plank soffit.
    for s in (-1.,1.):
        for k in range(2):
            y=-4.977 if k==0 else -1.034
            for j in range(8):
                x=s*(.437+j*.391)
                z=7.659+(.437+j*.391)*.143
                g=c(617+abs(j-5)*.49+(s>0),base,rot,629+abs(6-j),0)
                g.box((x,y,z-.439),(.384,.289,.162),oak(0))
                g.beam((x,y,z-.55),(s*1.979,y,4.254),.128,.151,'Timber')
                if j in [0,4,7]:
                    g.box((x,y,z*.5-.297),(.193,.192,z-.439),'Timber')
                    g.box((x,y,.093),(.477,.617,.181),oak(0,1))
    for j in range(20):
        z=.05+j*.416
        g=c(lift('P',1,z+.416)+.68,base,rot,drop=.071)
        g.roughblock(0,-3.106,z+.208,.773,4.394,.405,.018,cool,.0068)
        g.roughblock(0,-5.31,z+.208,.851,.34,.404,.017,white,.0067)
    for s in (-1.,1.):
        for j in range(8):
            x=s*(.432+j*.391)
            z=7.948+(.432+j*.391)*.143
            g=c(622.963+abs(j-4)*.583+.487*s,base,rot,drop=.048)
            g.roughblock(x,-3.186,z,.391,4.108,.631,.011,white if j%3 else cool,.003)
        # Recessed, nearly semicircular lower edge of the unfinished tympanum.
        for j in range(11):
            w=.417*(j+.54)
            z=8.214+.108*w+.019*w*w
            g=c(626.5+j*.566-.846*s,base,rot,drop=.071)
            g.box((s*w,-3.628,z),(.422,2.041,.62),HNY)
            g.box((s*w,-4.671,z+.299),(.422,.424,.167),white)
        for j in range(21):
            z=9.12+j*.641
            g=c(641.826+z*.916+.5*s,base,rot,drop=.098)
            u=3.684+.379*ease((z-13.)/6.)
            for i in range(4):
                x=(i+.5)*u*.25
                v=abs(x)
                y=-2.593-.131*v-.094*(z-8.)
                g.roughblock(s*x,y,z,u*.25-.006,3.131,.636,.011,rng.choice(stock),.007)
        # Hinged hardwood leaves fitted only after building access has finished.
        for j,x in enumerate([s*1.876,s*11.371]):
            w=2.962 if not j else 4.446
            h=6.427 if not j else 5.433
            g=c(675+int(s>0)+j,base,rot,799,0)
            g.box((x,-3.932,h*.5+1.156),(w+.143,.166,h+.84),'Recess')
            for i in range(12):
                u=x-w*.5+w*(i+.5)/12
                g.box((u,-4.292,h*.5+1.148),(w/12-.017,.347,h),oak(2,-1 if i%3 else 0))
                for z in [1.633,h+.798]:
                    g.rod((u,-4.47,z),(u,-4.499,z),.029,'Wrought',6)
            for z in [1.846,3.068,h+.338]:
                g.box((x,-4.475,z),(w,.094,.111),'Wrought')
    c.build()
def muntants(cat):
    # West front. Standard and ledger heights meet the masonry lifts. Lines of
    # angle braces interrupt at the access and the loading stages. Timber floors.
    rng=Random(1961)
    bright=patinated('Acoblament',.317)
    tube=mat('Galvanitzat mat','786e5e',.733,.447)
    rust=mat('Barra oxidada','694a33',.769,.274)
    stained=mat('Muntants • acer fosc','514c3d',.711,.328)
    steel=[stained,tube,tube,stained,rust]
    c=Course('Bastides a Sardenya',cat)
    h=2.013;boards=[oak(1,-1),oak(1),oak(1,1),'Formwork']
    for s in [-1.,1.]:
        x=-42.659
        y0=1.717
        lim=21.996
        count=9
        def p(t,off,z):return (x+off,s*blend(y0,lim,t/count),z)
        for j in range(count):
            hh=11 if j<6 else 10 if j<8 else 7
            for k in range(hh):
                z=k*h;z1=z+h
                a=round(606.4+k*3.44+j*.39+1.381*s+1.372*sin(.79*j+.37*k))
                b=round(672.714-k*1.857+j*.334+2*s)
                if b<=a+3:continue
                off=[-.714,.713]
                g=c(a-2,struck=b+1,drop=0)
                for e,y in enumerate(off):
                    for u in [j,j+1] if j==count-1 or k==hh-1 else [j]:
                        g.rod(p(u,y,z-.079),p(u,y,z1+1.021),.044,rng.choice(steel),8)
                        if k==0:g.box(p(u,y,.088),(.616,.375,.151),oak(0))
                    g.rod(p(j-.027,y,z1-.179),p(j+1.036,y,z1-.179),.037,rng.choice(steel),7)
                    if (e+j+k)%3!=1:
                        diag=[tube,rust,tube,'Timber',tube,bright][(7*j+k*3+e+int(s>0))%6]
                        if (j//2+e+k)%3==1:g.rod(p(j+1,y+.063,z+.109),p(j,y+.047,z1-.089),.037,diag,7)
                        else:g.rod(p(j,y+.063,z+.109),p(j+1,y+.047,z1-.089),.037,diag,7)
                    if j%2 and e==0:g.rod(p(j,y-.043,z1-.075),p(j+1,y-.047,z+.074),.033,rng.choice(steel),6)
                    for q in [.065,.996]:
                        g.rod(p(j,y,z1-.177+q*.13),p(j,y,z1-.032+q*.13),.053,bright,7)
                        g.rod(p(j,y-.084,z1-.131+q*.13),p(j,y+.085,z1-.131+q*.13),.023,rust,6)
                    if (j+k)%2==1:g.rod(p(j,y,z1+.826),p(j+1,y,z1+.823),.028,bright,6)
                g.rod(p(j,-.983,z1-.109),p(j,.938,z1-.109),.059,rng.choice(steel),7)
                if k%2==1 and j%3==0:
                    g.rod(p(j,.717,z1-.219),p(j,4.771,z1-.232),.039,bright,6)
                g=c(a-1,struck=b,drop=0)
                g.rod(p(j,.712,z),p(j,-.714,z1-.094),.041,tube,6)
                if j in (1,4,7) and k%2==0:
                    g.beam(p(j-.053,-.758,z1-.117),p(j+1.06,-.758,z1-.112),.093,.102,'Timber')
                # One in three bays remains open after the crew has raised its boards.
                f0=b if k in [1,4,7,9] or j in [0,3,6] else min(a+12,b)
                g=c(a,struck=f0,drop=0)
                for l in range(rng.randint(4,6)):
                    v=(l-2.56)*.244
                    g.box(p(j+.489,v,z1-.041+rng.uniform(-.008,.007)),(.237,(lim-y0)/count+rng.uniform(.012,.148),.093),rng.choice(boards),rng.uniform(-.009,.007))
                if j in [2,8] and k%2==0:
                    g.box(p(j+.499,-.724,z1+.101),(.037,(lim-y0)/count+.01,.184),oak(1,1))
                if (j==0 or j==8) and k%2==0:
                    g=c(a-1,struck=b,drop=0)
                    pos=p(j+.63,-1.244,z)
                    for l in (-1,1):
                        g.rod(p(j+.63+.105*l,-1.244,z),p(j+.63+.105*l,-.771,z1+.493),.029,'Timber',6)
                    for it in range(8):
                        z0=it*.303+.109
                        g.rod(p(j+.516,-1.244+.467*z0/(h+.493),z+z0),p(j+.744,-1.244+.467*z0/(h+.493),z+z0),.021,'Timber',6)
                if (j+2*k+int(s>0))%5==2:
                    g=c(a+1,struck=f0,drop=0)
                    for j1 in range(1+(j+k*3+int(s>0))%6):
                        g.roughblock(*p(j+.133+.156*(j1%3),.136+.077*sin(j*3+k),z1+.128+.258*(j1//3)),.296,.321,.241,.011,white0() if j1%2 else PAS,.0047,.086*sin(.491*j1+j))
                    g.cyl(*p(j+.711,-.383,z1+.002),z1+.339,.129,'Formwork',11,.197)
                    g.hoop(*p(j+.711,-.383,z1+.331),.198,.011,bright,12,5)
                if (2*j+k+int(s>0))%6==3 and f0-a>6:
                    pos=p(j+.754,-.074,z1+.014)
                    role=['chammercycle','cduckcycle','clift','chammercycle','cduckcycle'][(j+3*k+int(s>0)*2)%5]
                    period=rng.randint(14,23)
                    handled,record=play(cat,pos,pi*.581+.22*s+.438*sin(4.961*j+k),role,rng.uniform(1.674,1.799),a+2,min(a+period+2,f0),a-(j*5+int(s>0)*3)%11,period+((k+j)%4)-2,True,cap=rng.choice(['736656','838477','b6a585']),costume=(k+j+int(s>0)*3)%6)
                    if role=='clift':
                        from performance import pailbridge
                        pailbridge(cat,handled,record,a-(j*5+int(s>0)*3)%11,period+((k+j)%4)-2,a+2,min(a+period+2,f0))
    c.build()
def white0():
    return D.materials.get('Calcària · 1960') or HNY

