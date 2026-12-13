"""Access decks, tendon heads, safety baskets, reinforcing cages and saddle supports
for the central lanterns. Temporary works and the movement of people from survey
to survey are interpreted from the Fundació and engineers' construction images."""
from cimboris import *
from performance import play
from bastidors import board,tubes
from farga import patinated
SUPORT=CT+'/10   Puntals i corones'
@lru_cache(None)
def batch():
    zinc=patinated('Cimboris • galvanitzat envellit')
    red=mat('Bastides • taronja d’obra','d8682e',.481,.322)
    green=mat('Bastides • reixa','3b7167',.618,.27)
    rail=mat('Protecció • galvanització nova','acafae',.375,.63)
    tarp=pbr('Paviment de treball','776a5d','weathered_brown_planks',2.416,.523,.012,.846,.319,.0011)
    white=mat('Bastida • blocs de niló','e4d7bc',.57,.18)
    return zinc,red,green,rail,tarp,white
def raising(first,last):
    # One internal working floor per stem. Lifted in stages as the wall rises.
    zinc,red,green,rail,tarp,white=batch()
    for k in ORDER:
        if first>TIME[k][-1]+8:continue
        n=N[k]
        x,y=XY[k];Z=HEIGHT[k]
        last_work={'M':1079,'K':1125,'L':1122,'J':1147,'A':1146,'X':1203}[k]
        data=[]
        for j,h in enumerate(Z):
            t=TIME[k][j-1] if j else 993
            tm=TIME[k][j] if j<len(Z)-1 else last_work
            if tm<=first or t>last:continue
            finish=round(tm)+1
            if tm>=last:finish=1441
            data.append((h,t,finish,j))
        for h,t,until,j in data:
            r=radius(k,h)
            z=h-(1.259 if k=='M' else .996)
            begin=round(t)+1 if t>=first else None
            if k=='M' and j in [M_LIFT,M_LIFT+1]:
                if j==M_LIFT:until=1028
                if j==M_LIFT+1:begin=1028
                if until<=first or begin and begin>last:continue
            if k=='X' and j==11 and first==1162:until=1201
            if k=='X' and j==12 and first==1162:begin=1201
            core(k,j,z,r,begin,until,x,y)
    visitors(first,last)
def core(k,j,z,r,begin,end,x,y):
    n=N[k]
    zinc,red,green,rail,tarp,white=batch()
    rng=Random(1048920+ORDER.index(k)*224)
    g=Geo((x,y,z))
    R=r-rib(k,z)-.563
    if R<1.018:return
    inner=max(.65,R-(2.273 if k=='X' else 1.553))
    for i in range(n):
        a=phase(k,i)
        near=k=='M' and j==M_LIFT+1
        if near and i in (M_FACE-1,M_FACE,M_FACE+1):continue
        if k=='X' and j==11 and i in (7,8,9):continue
        ang=a-pi/n+.006
        b=a+pi/n-.006
        def pt(t,d,h):return polar(0.,0.,h,d,t)
        mats=[board(rng.randrange(5)),tarp,zinc,tarp]
        for q in range(3):
            g.sector(0.,0.,ang,b,blend(inner,R,(q+.006)/3.),blend(inner,R,(q+.994)/3.),-.097,-.014,mats[q],2)
        for h in [.46,.989]:
            g.pipe([pt(t,inner,h) for t in [ang-.008,a,b+.008]],.023,rail,6)
        for A in [ang,a]:
            g.rod(pt(A,inner,-.33),pt(A,inner,1.057),.033,zinc,7)
            g.rod(pt(A,inner,-.177),pt(A,R,-.177),.07,red if i%3==0 else zinc,6)
            g.rod(pt(A,inner,-.206),pt(A,R,-1.297),.047,zinc,6)
            g.rod(pt(A,R,-2.077),pt(A,R,1.76),.041,zinc,7)
            g.rod(pt(A,R+.241,1.317),pt(A,R,1.643),.039,rail,6)
            for w in [-.193,.046,.891]:
                g.rod(pt(A,R-.047,w),pt(A,R+.081,w),.081,rail,7)
        g.sector(0.,0.,ang,b,inner-.031,inner+.014,-.03,.167,green if i%2 else red,2)
        # Steel eye plate with outgoing dowels on both edges.
        for value in [ang+.045,b-.045]:
            g.rod(pt(value,R+.373,1.114),pt(value,R+.373,1.519),.031,'Steel',8)
            g.rod(pt(value,R+.373,1.264),pt(value,R+.373,1.364),.074,zinc,6)
        if i%3==0:
            g.box(pt(a,R-.583,.082),(.721,.309,.174),green if i%2 else zinc,a+pi/2)
        if i%4==2:
            g.cyl(*pt(a,R-.547,0.)[:2],.0,.324,.186,white,12)
            g.hoop(*pt(a,R-.547,0.)[:2],.313,.188,.018,red,12,5)
        if near or k=='X' and j>6:
            # Tubular alignment horses, brackets & upper walkways.
            for t in [ang,b]:
                g.rod(pt(t,R-.057,.31),pt(t,R-.114,2.462),.044,zinc,7)
                g.rod(pt(t,R-.091,2.019),pt(t,R+.27,1.337),.033,zinc,7)
                g.rod(pt(t,R-.056,.37),pt(a,inner+.051,.156),.035,zinc,7)
            for h in [1.707,2.211]:
                g.pipe([pt(t,R-.144,h) for t in [ang,a,b]],.023,rail,7)
        if i%5==1:
            # Access ladder with stand-off and a folded safety mesh.
            for q in [-.212,.212]:
                A=a+q/R
                g.rod(pt(A,R-.42,-.11),pt(A,R-.42,1.93),.036,rail,8)
            for l in range(7):
                g.rod(pt(a-.212/R,R-.42,l*.281+.174),pt(a+.212/R,R-.42,l*.281+.174),.023,zinc,7)
        if i%3==0 and r>3.24:
            g.rod(pt(a,R-.684,-.047),pt(a,R-.737,2.209),.046,red if i%2 else rail,7)
            g.rod(pt(a,R-.661,1.136),pt(a,R-.033,1.463),.046,zinc,7)
            g.beam(pt(a,R-1.221,2.11),pt(a,R-.181,2.11),.074,.078,zinc)
            g.rod(pt(a,R-1.096,2.076),pt(a,R-1.096,.521),.014,'Cable',5)
    if k=='M':
        # Temporary polythene and steel grating across the open core.
        g.cyl(0,0,-.372,-.234,inner+.064,tarp,n*2)
        for ang in circle(8):
            g.beam((0.,0.,-.156),pt(ang,inner+.137,-.156),.168,.189,green)
        g.hoop(0.,0.,-.132,.7,.077,red,16,6)
        if j==M_LIFT+1:
            # Planks cover the spokes in the active arc. Loosely coiled line,
            # shoring timber, two gang boxes and a corner of the dust sheet.
            for l in range(11):
                u=.322*(l-5)
                g.box((.186,u,-.037),(3.416,.305,.071),board(l%5),.011)
            for x,y,a in [(-1.121,.798,-.283),(.792,-1.047,.087)]:
                g.box((x,y,.198),(.834,.528,.386),green,a)
                g.box((x,y,.411),(.861,.549,.053),tarp,a)
                for dx in (-.272,.272):g.box((x+dx,y-.245,.348),(.053,.072,.113),zinc,a)
            for j0 in range(5):
                pts=[]
                for r in range(36):
                    a=r*T/35.
                    d=.393+.036*j0+.024*sin(a*4+j0)
                    pts.append((d*cos(a),.226+d*sin(a)*.764,.045+.021*sin(a*3.227+.583*j0)))
                g.pipe(pts,.017,'291f17',7)
            for l in range(20):
                def U(a,d):return (-1.142+a*.11,.847+d, .479+.056*sin(a*2.114+d)+.093*cos(d*5.831))
                g.panel([U(l,0),U(l+1,0),U(l+1,.694),U(l,.694)],white if l<15 else tarp)

    if k=='X':
        # Stacked crates on the wide upper annulus.
        for i,a in enumerate(circle(6,.331)):
            if j==11 and i in (3,4,5):continue
            x1,y1,z1=pt(a,(R+inner)*.5,.096)
            for u in [-1.,1.]:
                g.box((x1+.419*u*cos(a),y1+.419*u*sin(a),.052),(.126,1.282,.144),board(1),a)
            for l in range(5):
                g.box((x1,y1,.141+.073*l),(.883,1.259,.057),white if i%2 else board(l%4),a)
            for u in [-1,1]:
                g.box((x1+.307*u*cos(a),y1+.307*u*sin(a),.445),(.048,1.284,.063),green,a)
    g.make('Via interior • '+k+' / '+str(j),SUPORT,begin,end)
def visitors(first,last):
    for k,j,count,t0,t1 in [('M',7,5,1028,1052),('X',0,6,1011,1048),('X',7,4,1130,1141),('L',15,1,1117,1118)]:
        if last<t0 or first>=t1:continue
        R=radius(k,HEIGHT[k][j])-1.53
        z=HEIGHT[k][j]-(1.259 if k=='M' else .996)
        for i in range(count):
            a=phase(k,[7,10,12,5,9][i] if k=='M' else i*2+1)
            p=polar(*XY[k],z,R,a)
            label=['wduck','vsight','vcarry','vhammer','wsignal','vlook'][i]
            play(SUPORT,p,a+pi*.5+.154*(i-2),label,1.639+.074*(i%3),t0,t1,t0-3+i*.614,16.743+1.417*i)
def climb_start(first,last):
    # Temporary cage inside the Jesus tower was built up before the first panel.
    x,y=XY['X']
    if first>1051:return
    zinc,red,green,rail,tarp,white=batch()
    g=Geo((x,y,85.))
    for i,a in enumerate(circle(12,pi/12)):
        for u in [-1.,1.]:
            b=a+u*.097
            pp=lambda d,z:polar(0,0,z,d,b)
            g.rod(pp(8.741,-.277),pp(8.741,1.432),.031,'Steel',7)
            for j in range(3):
                g.rod(pp(8.724,.231+j*.358),pp(8.937,.231+j*.358),.067,zinc,7)
            g.rod(pp(8.171,-.941),pp(8.691,1.279),.054,zinc,7)
        g.hoop(0.,0.,.134+.073*i,2.491,.062,zinc,24,6)
        g.rod(polar(0,0,-.15,2.472,a),polar(0,0,2.92,2.472,a),.056,red,7)
        g.rod(polar(0,0,2.472,2.472,a),polar(0,0,1.76,2.472,a+pi/6),.046,rail,7)
    g.make('Gàbies prèvies al primer nivell',SUPORT,1,1048)

