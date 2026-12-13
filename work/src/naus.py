"""Shot eight. 1978 to 2009. West profile, five naves, crossing.
The principal point approaches the corridor from the Mallorca end."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from bosc import *
from machina import frenet
from pedres import llevant
from ponent import stone
from instants import *
from air import veil,horizon
from brisa import breeze,silhouette
PLAN=[
(704,-220.871,97.771,126.914,-4.813,.664,37.036,24.814),
(710,-232.145,85.751,135.917,-3.711,-.105,38.131,26.489),
(718,-226.147,26.371,157.515,-4.132,-1.418,38.451,26.021),
(725,-182.417,-64.176,161.194,-6.198,-5.133,30.577,25.371),
(732,-105.439,-128.366,125.813,-5.817,-14.31,15.831,26.244),
(739,-37.178,-117.296,71.314,-3.456,-24.46,9.718,28.182),
(745,-10.253,-81.943,29.883,-4.732,-32.266,13.114,31.82),
(748,-6.232,-70.318,21.168,-5.241,-35.735,14.308,33.467),
(751,-3.03,-62.661,14.969,-4.913,-34.873,14.148,31.065),
(756,-.673,-52.222,8.738,-4.743,-33.128,13.862,24.193),
(762,.534,-43.767,6.448,-4.429,-28.485,18.146,21.337),
(769,1.053,-36.497,7.832,-4.161,-24.443,23.833,19.55),
(777,1.114,-29.258,9.676,-2.144,-20.317,29.632,17.534),
(785,.911,-23.641,10.232,-.793,-16.117,33.815,16.222),
(792,.041,-19.418,9.616,.417,-10.839,32.767,16.421),
(799,-1.249,-15.471,8.244,1.496,-4.921,29.334,17.336),
(807,-1.714,-11.891,6.172,1.716,2.217,24.674,19.277),
(815,-1.648,-9.58,5.067,.611,4.511,24.989,20.082),
(822,-1.046,-8.662,4.624,.233,3.578,28.31,20.416),
(832,-.441,-7.333,5.611,-.032,1.125,36.378,19.447),
(839,-.166,-6.342,7.066,.042,.773,41.984,18.917),
(843,-.037,-5.927,7.968,-.011,.551,43.177,18.653)]
def naus(t):return frenet(PLAN,t)
SKY=[
(704,2,-142,20,5.915,'ffcc97',1.142,.281),
(713,2,-156,14,4.927,'ffbc76',.877,.298),
(727,1,-126,31,6.527,'ffe5b9',1.483,.312),
(736,3,-101,42,3.835,'ffffef',4.114,.472),
(746,1,-37,35,5.821,'ffe7bb',1.393,.297),
(756,0,-16,18,6.036,'ffd7a2',1.146,.286),
(769,1,-36,37,6.566,'ffeabe',1.317,.302),
(778,1,-77,47,4.774,'ffefd5',2.345,.32),
(789,1,-126,36,5.913,'ffebcd',1.592,.211),
(802,2,-153,24,6.216,'ffdbad',1.281,.261),
(813,2,-174,14,5.11,'ffb373',.951,.289),
(824,3,-131,32,4.191,'ffeed9',5.881,.321),
(832,1,-38,37,6.637,'fff2da',1.62,.294),
(843,0,-21,16,6.117,'ffc979',1.284,.276)]
def build():
    t=704
    llevant();stone()
    if 'temp' in args:closeground(modern=True)
    else:
        parc(2009)
        apse(new=True)
        campaniles('N',t,True);nativity(t,True)
        campaniles('P',t,True);passion(t,True)
        from treball import patina
        patina()
    forest(t,True)
    if 'basic' in args:canopy(t,True)
    else:
        from voltes_registrades import stages
        stages(t)
        from jerusalem import creuer,llum
        creuer(t)
        llum()
    naveout(t,True)
    stained_walls(t,True)
    if 'stud' in args:
        from bastidors import pilars
        pilars(CONSTRUCTION)
        from encofrats import vaults
        vaults(CONSTRUCTION)
    elif 'shell' not in args:
        from altures import site
        site()
    note('Càmera de les naus')
    camera('08   Bosc de pedra   •   1978 — 2009',704,843,naus,stop=5.159)
    sunlight(SKY)
    atmosphere(glow=.111,haze=.957)
    breeze(sc,704,843);silhouette(sc)
    sc.cycles.diffuse_bounces=3
    veil(sc,.882,(.482,.572,.712,1))
    horizon(sc,(.482,.572,.712,1),.211)
    from together import combined
    combined(sc)
    sc.frame_start=704;sc.frame_end=843
    anim(sc.view_settings,'exposure',[(704,-.216),(739,-.183),(748,-.107),(755,.114),(767,.317),(779,.793),(789,1.028),(801,.686),(811,.534),(825,.792),(838,1.354),(843,1.683)])
    anim(sc.render,'motion_blur_shutter',[(704,.143),(721,.128),(730,.116),(740,.114),(749,.097),(758,.159),(775,.207),(793,.204),(815,.226),(837,.217),(843,.211)])
    finish(option('take','NausA'),'707,733,749,756,774,788,804,817,828,840',768)
build()
