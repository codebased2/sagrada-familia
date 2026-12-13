"""The raised presbytery and the double choir behind the altar.
Measurements from fitted views and the SF09 booklet. 2014 frontal photograph,
https://commons.wikimedia.org/wiki/File:Main_altar_-_Interior_of_Sagrada_Fam%C3%ADlia_-_Barcelona_2014_(2).JPG .
The number of seats is documented. Their row spacing is inferred.
"""
from vidre import *
from random import Random
CENTRE=V((.071,15.05,2.))
@lru_cache(None)
def finishes():
    coral=pbr('Graons de pòrfir','815753','marble_01',2.439,.431,.0011,.282,.367,.00043)
    rim=pbr('Cantonada polida','a66d62','granite_tile',1.889,.391,.0012,.281,.318,.00041)
    ivory=pbr('Pedra del presbiteri','d3c7b5','marble_01',1.915,.317,.002,.281,.176,.00054)
    seat=pbr('Noguer del cadiram','724524','weathered_brown_planks',1.936,.375,.003,.396,.318,.00067)
    line=mat('Forja del cor','312823',.377,.669)
    brass=mat('Llautó dels ciris','dea84a',.208,.847)
    return coral,rim,ivory,seat,line,brass

def rail(g,p,q,loops):
    coral,rim,ivory,seat,line,brass=finishes()
    origin=V(p);d=V(q)-V(p);e=V((0,0,1))
    def r(a,z):return origin+a*d+e*z
    g.rod(r(0,.989),r(1,.989),.027,line,9)
    for i in range(loops+1):
        t=i/loops
        g.rod(r(t,-.013),r(t,1.034),.023,line,8)
        g.sphere(r(t,1.071),(.037,.038,.046),brass,8,6)
        if i==loops:break
        for u in [-1,1]:
            g.pipe([r((i+j/18.)/loops,.497+u*.373*sin(pi*j/18.)+.076*cos(pi*j/9.)) for j in range(19)],.011,line,6)
def platform():
    coral,rim,ivory,seat,line,brass=finishes()
    g=Geo();h=2.
    # D-shaped base with a drummed apse return and broad frontal stair.
    g.box((0,16.81,.985),(16.357,11.957,2.03),ivory)
    g.cyl(.0,22.555,-.124,2.,8.222,ivory,96)
    for j in range(12):
        z=h*(j+1)/12.;y=6.287+.397*j
        g.box((0,y,z*.5-.079),(5.617,.413,z+.158),coral)
        g.box((0,y-.199,z-.024),(5.628,.057,.045),rim)
        for k in range(8):
            g.box(((k-3.5+.5*(j%2))*.704,y,z+.001),(.002,.391,.001),'3f2a22')
    for side in [-1,1]:
        g.box((5.475*side,10.515,.98),(5.349,1.004,2.041),ivory)
        g.box((5.475*side,10.399,2.019),(5.397,.981,.041),rim)
        rail(g,(2.809*side,6.211,.176),(2.808*side,10.687,2.),6)
        rail(g,(2.81*side,10.389,2.),(7.39*side,10.398,2.),8)
        rail(g,(7.941*side,10.467,2.),(7.941*side,20.099,2.),17)
    g.make('Graons i barana • presbiteri',CHANCEL,bevel=.0037)
    # Steel candlestick trestles. The single block does not depend on them.
    g=Geo(CENTRE)
    altarstone=pbr('Ara de pòrfir','946b68','marble_01',.933,.526,.00212,.338,.486,.00061)
    g.box((0.,0.,.465),(2.72,1.079,.93),altarstone)
    g.box((0.,0.,.944),(2.767,1.112,.032),ivory)
    for side in [-1,1]:
        for j in range(3):
            xx=(1.028+.156*j)*side
            g.box((xx,-.552,.486),(.068,.028,.942),brass)
            g.cyl(xx,-.416,.96,1.013,.047,brass,12,.053)
            g.cyl(xx,-.416,1.012,1.241,.032,mat('Ciris de cera','f1e2b7',.623,.073,.364),12)
            g.cyl(xx,-.416,1.242,1.254,.004,'482b14',7)
        g.box((side*1.052,-.571,.947),(.676,.024,.052),brass)
    g.make('L’altar major · 2,72 m',CHANCEL,bevel=.0053)
    # Suspended-bell ambo and a separate table and lectern across the steps.
    g=Geo()
    g.lathe(-4.044,14.138,[(1.99,.219),(2.082,.312),(2.391,.148),(2.767,.155),(3.051,.199),(3.191,.391),(3.247,.464)],coral,52,smooth=True)
    g.box((-4.044,14.139,3.263),(1.13,.678,.074),ivory)
    g.rod((-4.226,14.317,3.308),(-4.226,14.35,3.526),.01,line,8)
    g.pipe([(-4.226,14.35,3.526),(-4.222,14.412,3.602),(-4.222,14.62,3.61)],.008,line,7)
    g.box((4.04,14.25,2.584),(.466,.452,1.172),seat)
    g.beam((4.04,14.04,3.228),(4.04,14.56,3.147),.756,.081,seat)
    g.rod((4.223,14.27,3.201),(4.211,14.318,3.51),.012,line,7)
    g.make('Ambó i faristol',CHANCEL,bevel=.004)

def choir_stalls():
    coral,rim,ivory,seat,line,brass=finishes()
    g=Geo()
    for sign in [-1,1]:
        for row in range(10):
            # The small rake faces obliquely to the centre aisle.
            a=.097*sign
            z=2.011+.044*row
            for j in range(7):
                x=sign*(1.846+j*.65)
                y=18.713+.822*row-.0112*x*x
                g.frame((x,y,z),-a)
                g.box((0,.013,-.035),(.683,.857,.091+2*(z-2)),seat)
                for v in [-1,1]:
                    g.beam((.269*v,-.21,0),(.247*v,.191,.471),.043,.043,seat)
                    g.beam((.261*v,.224,0),(.239*v,-.213,.467),.041,.042,seat)
                    g.beam((.251*v,.189,.332),(.258*v,.238,.852),.043,.037,seat)
                    g.box((.26*v,.029,.628),(.078,.398,.043),seat)
                g.box((.0,.0,.472),(.548,.427,.067),seat)
                for k in range(5):
                    g.box(((k-2)*.109,.221+.0112*(k-2)**2,.742),(.111,.047,.19+.021*cos(k*pi*.25)),seat)
    g.frame()
    g.make('Cadiral • 140 seients',CHANCEL,bevel=.004)
    # Raised cathedra between the divided wooden cases.
    g=Geo((.057,28.482,2.0))
    g.box((.0,.33,.185),(3.144,2.521,.366),seat)
    g.box((.0,.02,.454),(2.681,1.88,.166),seat)
    for s in [-1,0,1]:
        h=2.823 if s==0 else 2.296
        g.box((s*.751,.234,.5*(h+.443)),(.762,.162,h-.414),line)
        g.box((s*.751,.131,.5*(h+.443)),(.678,.103,h-.527),seat)
        g.box((s*.751,-.014,.974),(.658,.653,.212),seat)
        for side in [-1,1]:
            g.box((s*.751+.317*side,-.083,1.056),(.061,.674,.437),line)
            if s:
                for j in range(22):g.sphere((s*.751+.342*side,.031,1.282+j*.047),(.011,.017,.011),brass,6,4)
    g.panel([(-.26,.069,.996),(.26,.069,.996),(.26,.069,1.451),(0,.069,1.652),(-.26,.069,1.451)],rim)
    for side in (-1,1):
        g.rod((.0,.031,2.409),(side*.157,.031,2.574),.021,brass,7,.046)
        g.rod((.0,.031,2.286),(side*.032,.031,2.524),.017,brass,6,.043)
    g.make('Càtedra episcopal',CHANCEL,bevel=.003)
def altar():
    from palmes import baldachin
    from canonada import organ
    from imatge import talla
    platform()
    choir_stalls()
    organ()
    baldachin()
    talla()
    from axial import east_window
    east_window()

