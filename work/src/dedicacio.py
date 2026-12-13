"""Shot 09 / the dedication. A continuation of the crane down to the nave."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from deambulatori import *
from machina import frenet
from voltes_registrades import stages
from jerusalem import creuer,llum
from orde import altar

TRAJECTORY=[
(844,-.033,-5.784,8.154,.0424,79.733,0.,18.742),
(850,.011,-5.061,8.921,-.021,78.195,0.,19.053),
(859,.344,-4.537,9.197,-1.415,71.951,0.,19.255),
(868,.935,-4.938,8.468,-2.413,60.417,0.,19.862),
(878,1.488,-6.736,6.347,-3.14,46.287,0.,20.616),
(889,1.763,-9.532,4.142,-3.807,33.191,0.,21.464),
(901,1.41,-11.967,2.42,-2.775,22.388,0.,22.371),
(916,.729,-13.34,2.049,-1.491,15.381,0.,24.211),
(926,.287,-13.27,2.162,-.417,13.011,0.,25.869),
(932,.147,-12.994,2.235,-.153,12.218,0.,26.687)]
def cam(t):
    p,(a,h,_),lens=frenet(TRAJECTORY,t)
    a=radians(a);h=radians(h)
    q=V(p)+V((sin(a)*cos(h),cos(a)*cos(h),sin(h)))*blend(36.23,26.915,ease(t))
    return p,q,lens
def fitout():
    if 'quiet' not in args:
        from altures import final_scaffold,final_apex
        final_scaffold(CONSTRUCTION,True)
        c=Course('Últims cindris del temple',CONSTRUCTION,844)
        final_apex(c)
        c.build()
    forest(844,False)
    stages(844,True,True)
    creuer(844,True)
    llum(True)
    stained_walls(844,True)
    from marbre import marble
    marble()
    from capelles import return_walls
    return_walls()
    shafts()
    altar()
    if 'visit' in args:
        from bancs import people,pews
        people();pews()
def sunlightinside():
    # Low western sun reaches the warmer panes. Light driven by the actual
    # mosaic shaders and the filtered clerestory lighting.
    sunlight([(844,0,-21,16,6.117,'ffc979',1.284,.276),
        (861,2,-46,24,5.826,'ffd79d',.881,.218),
        (878,2,-100.11,27,8.592,'fff1c8',.617,.192),
        (890,2,-124.1,20.98,16.41,'ffecb8',.582,.151),
        (897,2,-135.416,17.811,18.834,'ffe3b9',.591,.162),
        (902,2,-138.924,16.49,19.86,'ffdfb8',.591,.167),
        (907,2,-139.491,16.317,19.914,'ffdfb8',.591,.167),
        (912,2,-139.523,16.306,19.916,'ffdfb8',.591,.167),
        (932,2,-139.531,16.302,19.916,'ffdfb8',.591,.167)])
    for j,(p,q,power,col,spread) in enumerate([
        ((-14.25,18.97,11.4),(1.748,23.68,7.12),756,'ffe3ab',7.13),
        ((12.49,18.74,12.36),(-3.0,19.47,8.98),844,'c6e6ff',6.615),
        ((1.175,12.167,18.73),(0,16.75,4.41),548,'ffefda',9.45),
        ((.458,22.61,41.541),(.12,22.24,67.54),5132,'ffd45e',8.346),
        ((.093,26.033,23.785),(.485,30.874,43.06),2315,'ffc940',5.484),
        ((-13.213,13.627,10.068),(-11.206,23.267,8.293),665,'ff9231',6.249),
        ((13.007,14.634,9.583),(10.423,24.511,8.479),783,'2576ff',6.876),
        ((-8.277,12.117,15.743),(-6.43,6.654,8.344),337,'ffad40',7.256),
        ((8.486,11.765,13.342),(5.251,5.128,9.788),487,'165aff',6.217),
        ((-23.719,1.991,14.268),(-6.,4.377,5.),1746,'ff790b',6.647),
        ((23.415,1.841,13.452),(6.,4.517,7.4),1851,'125bff',6.551),
        ((-9.043,-10.215,11.731),(4.64,5.4,10.321),877,'3b53ff',6.077),
        ((-1.631,12.644,7.782),(.093,14.564,2.354),326,'ffe0a2',2.391),
        ((-9.225,-7.283,8.386),(-2.4,-1.426,1.742),624,'ffd2b2',7.625),
        ((10.674,-10.,11.216),(-.28,-.71,4.176),636,'d5dfff',7.223)]):
        li=lamp('Reflex de la capella '+str(j),'AREA',p,q,power,col,spread)
        delay=(j*5)%12
        anim(li.data,'energy',[(844,.017*power),(846+delay,.035*power),(857+delay,.738*power),(868+delay,power),(910,power*1.043),(932,power*.94)])
    atmosphere(glow=.141,interior=True)
    sc.cycles.diffuse_bounces=3
    sc.cycles.max_bounces=6
    sc.cycles.transparent_max_bounces=8
    anim(sc.view_settings,'exposure',[(844,1.679),(848,1.504),(853,1.269),(872,.684),(890,.585),(904,.713),(920,.722),(932,.739)])
    anim(sc.render,'motion_blur_shutter',[(844,.198),(864,.201),(875,.193),(889,.264),(907,.316),(932,.329)])
def setup():
    fitout()
    dolly=camera('09   Dedicació   •   2010',844,932,cam,stop=5.394)
    anim(dolly.data.dof,'aperture_fstop',[(844,5.07),(876,5.991),(903,4.411),(932,3.781)])
    sunlightinside()
    sc.frame_start=844;sc.frame_end=932
    finish(option('take','DedicacioA'),'844,863,874,885,891,909,921,932',909)
if __name__=='__main__':setup()

