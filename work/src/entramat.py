"""Tube, coupler and the timber skin used to close the Passion porch.
Construction follows the lower vs upper split visible in the 1973/76 photos."""
from cranes import *
from ponent import zlow,dlow,RANGES
from performance import play,pailbridge,move
from milieu import pot,handbarrow
from random import Random

def cimbres(cat):
    rng=Random(1936)
    base,rot=portframe('P')
    galva=mat('Bastida · galvanitzat','706f67',.664,.428)
    rusty=mat('Bastida · puntal usat','886647',.703,.189)
    m0=[galva,galva,galva,rusty,rusty,'Steel']
    # Falsework springs from the actual level of the porch, with a gap for
    # the tower-crane base. Sister standards carry the upper bearers.
    c=Course('Cindri del pòrtic',cat)
    for s in (-1,1):
        for bay in range(12):
            xc=1.875*bay
            if not bay:xc=.16
            a=644+round(bay*1.47)+2*int(s<0)
            strikes=round(684+1.42*bay+int(s>0))
            H=zlow(xc)-.863
            n=round(H/1.92)
            for e in (-1,1):
                d=-dlow(xc)+e*1.159
                m=rng.choice(m0)
                for k in range(n):
                    z=H*k/n;z1=(k+1)*H/n;f=a+round(k*1.196)
                    g=c(f,base,rot,strikes+round(4.*(1-k/n)),0)
                    x=xc*s
                    q=V((x,d,z1))
                    g.rod((x,d,z-.152),(x,d,z1+.289),.051,m,7)
                    if k==0:g.box((x,d,.061),(.617,.674,.167),'Timber')
                    g.cyl(x,d,z1-.133,z1+.122,.089,'Wrought',8)
                    if e==1:g.rod((x,d,z1),(x,d-2.321,z1),.066,rng.choice(m0),6)
                    if k%3==0 and e==1:
                        g.rod((x,d,z),(x,d-2.318,z1),.066,rusty,6)
                    if bay<11:
                        x2=(bay+1)*1.875
                        p=(x2*s,-dlow(x2)+e*1.159,min(z1,zlow(x2)-.742))
                        g.rod(q,p,.048,galva,6)
                        if (bay+k)%2:
                            g.rod((x,d,z),p,.046,rng.choice(m0),6)
                        if (k in [2,4,7] or k==n-2) and e<0:
                            g= c(f+1,base,rot,strikes,0)
                            for j in range(5):
                                g.beam((x,d+.264*j,z1+.081),(x2*s,p[1]+.264*j,p[2]+.081),.243,.089,'Formwork')
                            g.rod((x,d,z1+1.021),(x2*s,p[1],p[2]+1.026),.042,m,5)
                if e<0 and bay<11:
                    g=c(a+n+1,base,rot,strikes,0)
                    x2=(bay+1)*1.875
                    for j in range(10):
                        g.beam((xc*s,d+j*.263,H+.037),(x2*s,-dlow(x2)-1.159+j*.263,zlow(x2)-.843),.254,.123,'Formwork')
                    g.beam((xc*s,d-.147,H-.126),(xc*s,d+2.632,H-.126),.247,.182,'Timber')
            if bay in [2,4,7,9]:
                for m,k in enumerate([4,n-2]):
                    a1=a+round(k*1.196)+3
                    e=strikes-1
                    x=xc+.871
                    z=H*(k+1)/n+.134
                    yy=-dlow(x)-.651
                    p=points2(*base[:2],rot,(s*x,yy,z))
                    player(cat,p,rot+pi+.186*s,'chisel' if m else 'stoop',rng.choice([SAPPER,'oil-rig-worker','factory-worker-character']),1.737,a1,e,13+bay//2)
    c.build()
def plataformes(cat):
    # Paired putlogs extend into openings below the masonry bed and carry
    # polygonal stages in staggered groups. A tied access ladder follows.
    code='P'
    name,rot,places,n,body,trim,smoke=CASES[code]
    rng=Random(1974)
    metal=mat('Bastida dels campanars','726c60',.565,.372)
    for k,(_,x,y,h) in enumerate(places):
        origin=(x,y,0.)
        count=round((h-26.5)/3.251)
        c=Course('Encofrat • campanar %d'%(k+1),cat)
        for j in range(count):
            z=blend(26.5,h-2.461,j/count);z1=blend(26.5,h-2.461,(j+1)/count)
            rx,ry=bellsize(code,k,z)
            rx+=.482;ry+=.482
            foot=round(lift(code,k,z-2.63))
            a=round(lift(code,k,z))
            b=max(a+3,round(lift(code,k,z1+4.199))+2)
            if z>h-10:b=min(703,b)
            if b<=a+1:continue
            def pt(i,e=0.,delta=0.):return (cos(i*T/14)*(rx+delta),sin(i*T/14)*(ry+delta),z+e)
            for i in range(14):
                if abs(cos(i*T/14))>.87 and (0<k<3 or cos(i*T/14)*(-1)**k>0):continue
                g=c(foot-1,origin,rot,b+1,0)
                g.rod(pt(i,-.113,-1.487),pt(i,-.114,.997),.069,metal,7)
                g.rod(pt(i,-2.177,-1.173),pt(i,-.149,.721),.057,'Steel',5)
                if i%3==0:g.rod(pt(i,-2.177,-1.173),pt(i+1,-.188,.721),.052,'Steel',5)
                g.rod(pt(i,-.391,.736),pt(i,2.714,.473),.058,metal,7)
                g.rod(pt(i,.082,.712),pt(i+1,2.412,.498),.042,metal,6)
                if (i+j+k)%3==1:g.rod(pt(i,2.412,.516),pt(i+1,.057,.717),.044,metal,6)
                if i+1==14 or abs(cos((i+1)*T/14))>.86:
                    g.rod(pt(i+1,-.151,.736),pt(i+1,2.731,.474),.057,metal,7)
                    g.rod(pt(i+1,-1.786,-1.103),pt(i+1,-.118,.727),.061,'Steel',5)
                g=c(a-1+(i%2),origin,rot,b,0)
                for n0 in range(6):
                    d=-.699+.255*n0
                    g.beam(pt(i,0,d),pt(i+1,0,d),.253,.097,'Formwork')
                for e in [.517,1.045]:g.rod(pt(i,e,.676),pt(i+1,e,.676),.038,'Cable',5)
                g.beam(pt(i,.128,.681),pt(i+1,.128,.681),.071,.143,'Timber')
            if j%2==1:
                g=c(a,origin,rot,b,0)
                p=pt(10.5,.059,-.132)
                ladder(g,p[0],p[1],p[2],z1-z+.866,.146,.357)
            if b-a>3 and j%4!=0:
                p=pt(9.55 if k%2==0 else 10.53,.049,.235)
                here=points2(x,y,rot,p)
                player(cat,here,pi*.631,rng.choice(['tend','watch','chisel']),rng.choice(['oil-rig-worker','factory-worker-character',SAPPER]),rng.uniform(1.622,1.811),a+1,b-1,11+j%7)
        c.build()
def equips(cat):
    rng=Random(1962)
    # Work on the inside face, mid-century records of the angled return.
    from paret import muntants
    muntants(cat)
    for s in (-1,1):
        scaffold(cat,(-28.232,11.639*s,-.01),pi/2,19.763,27.122,610+s,653+s,668+s*2,2.314,True,True)
        scaffold(cat,(-36.287,20.071*s,.011),pi if s>0 else 0.,13.761,26.756,609+s,653+s,664+s,2.511,True,True)
        derrick(cat,-44.693,22.439*s,.064,9.413,12.581,577,632+s,-s*.816,.771,True,31,1.467,7.314,'Polispast')
    cimbres(cat)
    plataformes(cat)
    from grua import primers
    primers(cat)
def taller(cat):
    from farga import patinated
    rng=Random(51445)
    steel=patinated('Travesses de ferro')
    from pati import shelter
    shelter(cat,569)
    from coberts import nau
    # Partial workshop and saw beds on the maritime half. Leave the school clear.
    for i in range(3):
        x=7.217+i*9.588
        nau(cat,x,-36.842,9.471,33.286-3.192*(i%2),6.62,576,704,.018)
    for i in range(3):
        shed(cat,-12.073-i*13.411,-30.146,11.593,7.117,3.921,576,704,.089-i*.054)
    for j in range(7):
        g=Geo()
        x0=8.291+5.691*j
        for j1 in range(7):
            p=rng.uniform(-18.612,-10.671)
            if x0>18.61 and p>-16.147:p-=8.797
            for l in range(rng.randrange(2,6)):
                x=x0+1.274*(j1%3);y=p-4.676*(j1//3)
                g.roughblock(x,y,.321+.627*l,1.202,.788,.59,.051,rng.choice(DRESSED),.026,.054*rng.random())
        g.make('Pedrera interior • estoc',cat,576,704-j%6)
    for i in range(18):
        p=(-2.717-5.987*(i%3)+rng.uniform(-.293,.291),-36.63-2.383*(i//3),.053)
        g=Geo(p,rng.random()*.094)
        for j in range(4):
            g.box((0,0,.14+.249*j),(5.127,1.256,.196),rng.choice([HNY,PAS,CUT]),rng.uniform(-.064,.087))
        g.make('Cantoneres en reserva',cat,576+i,704)
    # Brake, delivery, and return along the long edge. Rails are clear of the pier footings.
    for j in range(7):
        a=570+j*16
        x=-49.834 if j<4 else -24.193
        y=-41.161 if j<4 else -25.318
        truck='beige-vintage-pickup-truck' if j<4 else 'blue-vintage-panel-van'
        # Outer runs use the eastern service lane after the porch footings start.
        if j>=4:x=44.83
        travel(cat,truck,(x,y,.048),(x+.086,41.275,.041),a,a+32,4.931 if j%3 else 4.579,.411)
    for j in range(23):
        y=rng.uniform(-34.,22.446)
        x=-51.94 if j%3 else -23.631
        a=rng.randint(570,685)
        b=a+rng.randint(15,31)
        if x<-40 and a>627:x=-23.088
        transit(cat,(x,y,.042),(x+.21,y+10.736,.04),a,b,rng.choice(['factory-worker-character',SAPPER,'oil-rig-worker','house-painter-character']),rng.uniform(1.632,1.799),'walk',period=9)
    rim(576,704)

