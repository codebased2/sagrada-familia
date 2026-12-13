"""Mass booklets, handbags with shoulder straps and two coats on the rear rail."""
from bancs import *
def folis(g,x,y,z,a,rng):
    g.frame((x,y,z),a)
    cream=mat('Paper • díptic','e9dfc9',.796)
    ink=mat('Tinta • díptic','413735',.598)
    red=mat('Portada • díptic','874232',.67)
    for i in range(4):
        g.box((0,0,.00048*i),(.149,.208,.00074),cream,rng.uniform(-.013,.036))
    for s in [-1.,1.]:
        g.rod((-.073,s*.096,.0015),(-.075,s*.096,.003),.0014,'Steel',4)
    g.box((.0,.074,.00253),(.107,.007,.00038),red)
    for j in range(3):
        g.box((.0,.058-.007*j,.00255),(.078+.013*j,.0019,.00043),ink)
    g.box((0,.013,.0026),(.009,.047,.00026),red);g.box((0,.021,.00261),(.033,.007,.00032),red)
def abric(g,x,y,z,i,rng):
    wool=pbr('Abric penjat • '+str(i),'36485e' if i else '734637','grey_plaster_02',.36,.462,.0013,.836,.216,.00024)
    welt=mat('Vora • folre blau','28333d' if i else '623a2e',.494,.013)
    g.frame((x,y,z))
    def p(u,v):
        t=(v-.46)*pi
        fold=.027*sin(17.83*u+.42+v)+.009*sin(33.423*u-.879*v)+.017*cos(6.91*u+v)
        d=.066+.024*t*t+fold
        yy=clamp(sin(1.447*t)*1.57,-1.,1.)*d
        zz=.068+.011*cos(17.1*u+v)-(.45 if v<.46 else .401)*(abs(t)/1.521)**1.364
        xx=.212*u+.036*sin(t+.79*u)+.022*sin(5.792*v)
        return (xx,yy,zz+.023*sin(u*4.134))
    for j in range(28):
        a=j/14.-1;b=a+1/14.
        for k in range(24):
            q=k/24.;r=(k+1)/24.
            g.panel([p(a,q),p(b,q),p(b,r),p(a,r)],wool)
            if j==27:g.rod(p(b,q),p(b,r),.004,welt,5)
        for e in (.001,.994):g.rod(p(a,e),p(b,e),.006,welt,6)
def bossa(g,x,y,z,a,i,rng):
    g.frame((x,y,z),a)
    hide=pbr('Bossa • cuir '+str(i),'745035' if i else '32252a','leather_red_02' if (BASE/'textures/leather_red_02').exists() else 'grey_plaster_02',.712,.493,.00074,.427,.324,.00014)
    edge=mat('Bossa • vora','38231e',.373,.177)
    brass=mat('Bossa • anelles','987247',.397,.581)
    body=[]
    for zz,r in [(0,.878),(.018,.991),(.077,1.),(.152,.944),(.204,.891),(.224,.827)]:
        body.append([(.174*r*cos(a)+.061*zz,.082*r*sin(a)+.007*cos(a*7)*zz,zz+.011*cos(2*a)) for a in circle(20)])
    g.strip(body,hide,True,True,True)
    g.pipe(body[-1],.006,edge,6,True)
    for s in (-1.,1.):
        p=[(.106*cos(pi*u/19)+.013,s*.061+.025*sin(3*pi*u/19),.191+.17*sin(pi*u/19)) for u in range(20)]
        g.pipe(p,.008,edge,6)
        for pp in (p[0],p[-1]):
            g.sphere(pp,(.012,.011,.012),brass,8,5)
def items():
    rng=Random(58116);g=Geo()
    for i,(s,r,n,offset) in enumerate([(-1,3,2,-.171),(1,2,1,.347),(-1,7,1,-.226),(1,5,0,.115),(-1,2,1,.338),(1,8,2,.246)]):
        folis(g,chair_x(s,n)+offset,row_y(r)-.011,SEAT+.002,.07+.21*cos(i),rng)
    for i,(s,r,n,offset) in enumerate([(-1,2,0,.632),(1,6,0,-.315)]):
        bossa(g,chair_x(s,n)+offset,row_y(r),SEAT+.002,rng.uniform(-.23,.13),i,rng)
    for i,(s,r,n,offset) in enumerate([(1,4,1,-.474),(-1,6,0,.245)]):
        abric(g,chair_x(s,n)+offset,row_y(r)-.274,.942,i,rng)
    g.make('Fulls, abrics i bosses',PEOPLE)
