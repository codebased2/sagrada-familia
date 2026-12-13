"""The navyard between two independent facades. Equipment & delivery staging.
Compare SF61149696, SFEA7A2497B, SF2A4F08525, SF91B48BAF9 and SF9C5E3AC31.
The studio roofs are dismantled before the facing walls and first arcade rise."""
from llevadores import lifting
from encofrats import *
from milieu import handbarrow
from formigo import rut
from farga import patinated
from random import Random
def stock(g,x,y,z,angle,style,rng):
    orange,gold,zinc,light,red,green=tubes()
    g.frame((x,y,z),angle)
    if style==0:
        # A-frame siding for cut panels, in welded pipe, with protective strips.
        u=3.316
        for j in [-1.,1.]:
            xx=u*.312*j
            for k in [-1.,1.]:
                g.rod((xx,.639*k,.097),(xx,.0,1.8),.047,green,7)
            g.box((xx,.0,.117),(.137,2.113,.192),green)
        for h in [.151,1.112,1.801]:
            g.rod((-u*.314,0,h),(u*.314,0,h),.063,zinc,8)
        for j in [-1.,1.]:
            for k in range(rng.randint(1,3)):
                w=rng.uniform(2.737,3.638)
                a=.498+k*.176
                for i in range(7):
                    h=.261+.213*i
                    g.box((0,j*(a-.065*i),h),(w,.143,.221),BONE if k%2 else PAS)
    if style==1:
        # Pallet of flat precast moulds, strapped to their wooden sleepers.
        count=rng.randint(4,10)
        h=.122*count
        for s in [-1.,1.]:g.box((s*.621,0,.096),(.136,1.367,.172),board(0))
        for i in range(count):
            g.box((0.,0.,.244+.122*i),(1.855,1.248,.117),board(rng.choice([2,2,3,4])))
            for s in [-1,1]:
                g.box((s*.091,s*.619,.216+.122*i),(1.523,.027,.031),zinc)
        for x0 in [-.561,.612]:
            for s in (-1,1):g.box((x0,s*.646,.185+h*.5),(.058,.03,h+.107),green)
            g.box((x0,.0,h+.197),(.058,1.298,.034),green)
    elif style==2:
        for j in range(2):
            g.box((-.991+j*1.914,0,.081),(.196,1.484,.172),board(4))
        for i in range(rng.randrange(2,5)):
            for j in range(7):
                a=(j-3)*.173+.053*(i%2);h=.252+.164*i
                len1=1.643+rng.uniform(-.144,.036)
                c=rng.choice([orange,zinc,zinc,red,green,'Wrought'])
                g.rod((-len1,a,h),(len1,a,h),.081,c,7)
                for s in [-1.,1.]:g.rod(((len1-.062)*s,a,h),((len1+.021)*s,a,h),.086,zinc,7)
    elif style>=3:
        m=rng.choice([LIT,BONE,PAS,HNY,'Granite • quartz','Basalt'])
        for i in range(rng.randrange(2,5)):
            z0=i*.428
            for j in [-1.,1.]:
                g.box((j*.583,0,z0+.047),(.051,1.488,.086),board(1))
            g.roughblock(.0,.0,z0+.253,1.972,1.348,.339,.035,m,.008,.014*sin(i))
    g.frame()
def crates(cat):
    rng=Random(11193)
    rust=patinated('Paquets de ferralla')
    orange,gold,zinc,light,red,green=tubes()
    g=Geo()
    for j in range(6):
        x=29.481+(j%2)*5.176;y=-45.7+j//2*10.551
        for k in range(4):
            shift=rng.uniform(-.133,.143)
            stock(g,x+shift,y+k*2.076,.0,shift,rng.randrange(5),rng)
    g.make('Magatzem • passadís',cat,729,798)
    for sign in [-1,1]:
        for j in range(6):
            x=sign*(10.926+1.099*(j%2));y=-46.1+j*6.816
            for it in range(2):
                a=725+j*2+it*22+rng.randint(0,4)
                b=a+22+rng.randint(-2,0)
                g=Geo()
                for k in range(rng.choice([1,2,3])):
                    stock(g,x+rng.uniform(-.317,.328),y+k*1.939,.022,.171*cos(k*j+sign),rng.randrange(5),rng)
                g.make('Preparació del fust',cat,a,b)
            # Bundled steel waiting alongside each pier.
            g=Geo((x+sign*2.274,y,.0),pi/2+.041)
            for k in [-1,1]:
                g.box((k*1.532,0.,.077),(.168,.934,.128),zinc)
            for i in range(3):
                for j2 in range(6):
                    dx=rng.uniform(-.167,.211)
                    g.rod((-2.224+dx,.113*(j2-3),.197+i*.103),(2.319+dx,.113*(j2-3),.196+i*.103),.052,rust,7)
            g.make('Gàbies i estreps',cat,724+j*2,750+j*3)
    for i in range(18):
        g=Geo()
        x=-2.717-5.987*(i%3)+rng.uniform(-.293,.291)
        y=-36.63-2.383*(i//3)
        g.frame((x,y,.031),rng.random()*.094)
        for j in range(4):
            g.box((0,0,.14+.249*j),(5.127,1.256,.196),rng.choice([HNY,PAS,CUT]),rng.uniform(-.064,.087))
        g.make('Cantoneres de la pedrera',cat,702,709+2*(i%5)+i%3)
    for i in range(15):
        x=rng.uniform(-11.9,3.3)
        y=rng.uniform(-36.127,-12.988)
        if abs(x)<3.5 or abs(x+7.5)<1.75:continue
        g=Geo()
        stock(g,x,y,-.019,rng.uniform(-.16,.185),3,rng)
        g.make('Bloc de la nau',cat,704,721+round(1.2*abs(x)))
    from coberts import nau
    # Formal sheds, stop blocks, old yard and temporary replacements.
    for i in range(3):
        nau(cat,7.217+i*9.588,-36.842,9.471,33.286-3.192*(i%2),6.62,699,723-[0,7,12][i],.018)
        shed(cat,-12.073-i*13.411,-30.146,11.593,7.117,3.921,699,712+3*i,.089-i*.054)
    for i in range(4):
        x=33.366+8.516*(i%2)
        y=-25.228-16.114*(i//2)
        if i in [1,3]:shed(cat,x,y,7.478,14.872,4.126,718+i*3,843,-.026,True)
    for x,y in [(24.122,32.566),(-35.293,35.441),(-30.81,-31.266)]:
        g=Geo()
        for j in range(11):
            stock(g,x+5.227*(j%2),y-4.836+j//2*2.443,.002,rng.uniform(-.129,.14),rng.randrange(5),rng)
        g.make('Tallers annexos',cat,707,807)
def slab(cat):
    orange,gold,zinc,light,red,green=tubes()
    dirty=pbr('Replà • calç i roderes','9a8779','grey_plaster_02',3.2,.412,.019,.831,.486,.0031)
    rut(dirty,.446)
    # Graded work floor, poured along each bay. Faces are flush at the joints.
    rng=Random(5732)
    for sign in [-1.,1.]:
        for k in range(3):
            for i in range(8):
                x=sign*(k+.5)*7.5;y=-48.75+i*7.5
                a=round(716+(2-k)*1.566+i*1.452+sign) if i<5 else round(765+(i-5)*4+sign+2*k)
                b=830+k
                g=Geo((x,y,-.014))
                g.box((0.,0.,-.142),(7.474,7.487,.289),dirty)
                for j in [-1.,1.]:g.box((0.,j*3.737,-.037),(7.482,.014,.058),zinc)
                g.make('Formigó de neteja',cat,a,b)
                g=Geo((x,y,-.007))
                for j in range(23):
                    t=(j-11)*.319
                    g.rod((-3.732,t,.013),(3.741,t,.013),.018,red,5)
                    g.rod((t,-3.72,.057),(t,3.72,.057),.018,zinc,5)
                for k1 in [-1,1]:
                    g.box((k1*3.712,0,.145),(.071,7.493,.267),board(0))
                g.make('Armadures de solera',cat,a-4,a)
                if i<3:
                    p0=(x+rng.uniform(-2.,2.),y+rng.uniform(-3.,3.),.058)
                    player(cat,p0,rng.uniform(-pi,pi),'tend',WORK,1.704,a-4,a+2,11)
                g=Geo()
                for j1 in range(5):
                    for j2 in range(5):
                        point=(x+(j1-2)*1.5,y+(j2-2)*1.5,-.045)
                        g.box(point,(1.496,1.496,.084),HNY if j1==2 and j2==2 else PAS)
                g.make('Col·locació del paviment',cat,b)
    # Glory side access. 2000 foundations and 2006 choir balcony in front of the naves.
    for j in range(6):
        x=(j-2.5)*7.5
        g=Geo()
        g.box((x,-52.281,.394),(7.482,3.119,.853),'Mortar')
        for s in [-1,1]:
            g.cyl(x+3.484*s,-52.541,.723,2.213,.434,'Mortar',12)
        g.make('Fonaments de la Glòria',cat,789+j,arrival=.14)
        for k in range(3):
            g=Geo()
            g.cyl(x+3.497,-52.443,1.193+4.23*k,5.688+4.23*k,.718,BONE,14,.671)
            g.make('Suports de les cantories',cat,811+j+k*2,arrival=.118)
        g=Geo()
        g.box((x,-51.382,14.531),(7.524,4.797,.927),BONE)
        g.beam((x-3.482,-52.544,12.319),(x+.011,-52.544,14.782),.787,.816,BONE)
        for l in range(4):
            g.cyl(x+(l-1.5)*1.875,-48.982,14.757,16.271,.077,'Steel',6)
        g.rod((x-3.75,-48.982,16.247),(x+3.75,-48.982,16.247),.061,'Steel',6)
        g.make('Cantoria sobre el portal',cat,819+j,arrival=.111)

def sanctum(cat):
    # Crypt support, with a small corrugated roof over the 1997–99 work.
    rng=Random(70052)
    orange,gold,zinc,light,red,green=tubes()
    matbase=pbr('Terratzo de l’absis','a38d72','grey_plaster_02',3.2,.358,.005,.849,.193,.002)
    g=Geo()
    g.cyl(0,23.5,-.48,.934,19.992,'Terracotta',38)
    g.box((0,15,.444),(39.621,17.281,.964),'Mortar')
    g.cyl(0,23.5,.93,.974,19.921,matbase,38)
    for j in range(10):
        g.box((0,3.021+j*.407,j*.091),(19.1,.416,.246),EARLY)
    g.make('Terrat de la cripta',cat,699)
    for j in range(11):
        g=Geo()
        stock(g,(j%3-1)*5.42,13.376+2.44*(j//3),.982,rng.uniform(-.26,.361),rng.choice([0,1,3,4,4]),rng)
        g.make('Pedra del creuer',cat,703,758+2*j)
    for i in range(9):
        x=6.724+2.618*(i%2);y=18.413+(i//2)*2.792
        g=Geo()
        stock(g,x,y,.986,pi*.5+rng.uniform(-.11,.03),rng.choice([1,1,2]),rng)
        g.make('Carretons del presbiteri',cat,757+i,799+i)
    # Ring of basal shafts and tapered forks around the chancel.
    c=Course('Deambulatori • suports',cat)
    for j in range(10):
        a=(j+.5)*pi/10.
        x=10.916*cos(a);y=23.447+10.916*sin(a)
        f=785+j%3+4*(j//5)+.85*min(j,9-j)
        g=c(f,(x,y,.969),a)
        g.cyl(.0,.0,.0,1.127,.793,'Basalt',18,.686)
        for k in range(6):
            g=c(f+1.531*k+1,(x,y,2.071+k*3.15),a)
            g.cyl(0,0,-.07,3.153,.582,'Basalt',14,.581,k*.031)
        g=c(f+11,(x,y,20.836),a)
        g.sphere((0,0,.432),(.983,.942,1.27),LIT,20,12)
        for k in range(4):
            az=.414+k*pi*.5
            g=c(f+12+.913*k,(x,y,21.312),a)
            g.rod((.142*cos(az),.142*sin(az),.16),(1.945*cos(az),1.945*sin(az),8.266),.482,LIT,12,.307)
        if j%2==0:trek(cat,x*1.312,y+1.367,27.34,f-2,f+14,836,2.116,1.895,k=j,work=j%4==0)
    c.build()
    final_scaffold(cat)
def final_scaffold(cat,dedication=False):
    orange,gold,zinc,light,red,green=tubes()
    for sign in [-1.,1.]:
        for i in range(3):
            y=18.757+7.611*i
            trek(cat,sign*8.071,y,58.129,803+i*3+sign,827+i*2+sign,865+i+int(sign>0),2.153,2.621,k=i,work=i==1 and not dedication,platforms=i%2==1)
            g=Geo()
            for v in [-1.,1.]:
                warren(g,(sign*8.071,y+v*.617,57.842),(sign*3.607,y+v*.617,57.842),green,zinc,1.424,1.147,.093)
                g.rod((sign*8.131,y+v*.617,53.141),(sign*4.628,y+v*.617,57.472),.087,orange,7)
            g.make('Suport de les bastides de l’absis',cat,828+2*i,865+i+int(sign>0))
def shifts(cat):
    rng=Random(58291)
    for i in range(12):
        a=688+i*11
        x=(-1)**i*(46.361-1.031*(i%3))
        y0=-42.628 if i%3 else 37.249
        vehicle='blue-vintage-panel-van' if i<6 else 'compact-cargo-van'
        travel(cat,vehicle,(x,y0,.097),(x+.06,-y0,.098),a,a+36,4.976,.606)
    for i in range(8):
        x=(1 if i%2 else -1)*(29.226+i%3*1.389)
        y=16.819+1.781*i if i%3 else -31.124
        name='beige-vintage-pickup-truck' if i<3 else 'compact-cargo-van'
        put(name,cat,(x,y,.046),rng.uniform(-.315,.441),start=719+8*i,end=748+8*i,length=rng.uniform(4.17,5.192))
    for i in range(68):
        s=(-1)**i
        if i%4==0:x=s*rng.uniform(39.9,43.07);y=rng.uniform(-34.163,35.713)
        elif i%4==1:x=s*rng.uniform(25.719,28.057);y=rng.uniform(-37.716,34.61)
        else:x=s*rng.uniform(2.973,4.528);y=rng.uniform(-48.,-21.)
        run=rng.uniform(5.441,10.232)
        a=rng.randint(718 if abs(x)>15 else 729,779)
        b=a+rng.randint(19,44)
        v=(x+.271*s,y+run,.004)
        if (y+run)>-1.307:v=(x+.171*s,y-run,.014)
        transit(cat,(x,y,.006),v,a,b,rng.choice([WORK,WORK,WOMAN,'oil-rig-worker','factory-worker-character']),rng.uniform(1.591,1.837),'walk',period=9)
    for i in range(23):
        x=(-1)**i*rng.uniform(1.821,2.427);y=rng.uniform(-52.,-17.)
        a=rng.randint(727,779)
        g=Geo()
        handbarrow(g,x,y,.001,rng.uniform(-.34,.571))
        pot(g,x+.517,y-.423,.002,.209)
        g.make('Morter en trànsit',cat,a,a+rng.randint(14,28))
        player(cat,(x+.773,y+.341,.011),-.668,'tend',WORK,1.707,a,a+11,12)
def site():
    cat=CONSTRUCTION
    note('Pati, circulació i magatzems')
    rim(702,844)
    rut(M('Ochre'),.632)
    slab(cat)
    crates(cat)
    sanctum(cat)
    shifts(cat)
    from pati import main as rear
    rear(cat)
    note('Puntals i cintres')
    pilars(cat)
    vaults(cat)
    from petxines import undercroft
    undercroft(cat)
    from esperes import tops
    tops(cat)
    note('Muntatge dels gruers')
    lifting(cat)

