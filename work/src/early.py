import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from crypt import *
from pedrera import masonry
from envellit import lime_rind,side_light
for matid,col in zip(DRESSED,['c4b395','ac9780','cfb89b','a78971','d1bca3','b3a28d','b79374']):
    lime_rind(matid,col,.714,1.043)
lime_rind(EARLY,'beaa93',.694,.862)
lime_rind(CUT,'cfbc9f',.688,1.279)
from groves import fields,renew_trees
from terrace import terrace
from milieu import activework,roughground
from furrows import braids
if 'void' not in args:
    land(era='early')
    fabric('historic',1534)
    avenues('historic',False)
    fields('01 • Barcelona/05   Horts particulars')
    braids('01 • Barcelona/05   Horts particulars')
crypt()
terrace()
masonry('03 • 1883 — 1889/07   Jornals')
activework('03 • 1883 — 1889/07   Jornals')
roughground('03 • 1883 — 1889/08   Entre les fustes')
from fill import closecut,allotments,foundations,closing_soil
closing_soil("03 • 1883 — 1889/09   Reblert")
foundations('03 • 1883 — 1889/09   Reblert')
closecut('03 • 1883 — 1889/09   Reblert')
allotments('01 • Barcelona/05   Horts particulars')
renew_trees()
from machina import frenet
PULL=[(71,-6.94,18.368,-6.726,-7.28,24.658,-8.574,43.526),
      (78,-6.667,17.032,-5.396,-7.343,25.182,-7.531,44.917),
      (84,-6.936,15.539,-3.959,-7.127,26.122,-7.727,47.48),
      (89,-7.923,13.468,-2.28,-6.727,26.668,-8.141,48.969),
      (97,-10.339,8.761,1.836,-5.813,27.292,-7.23,44.614),
      (106,-12.28,3.083,7.439,-2.743,27.81,-5.617,36.451),
      (122,-9.32,-9.648,16.829,.461,26.041,-2.678,32.983),
      (141,8.17,-19.116,26.18,.569,24.717,-1.36,30.058),
      (165,31.858,-18.837,32.096,.289,23.654,.116,29.488),
      (185,44.579,-9.363,33.562,.106,23.014,.397,29.316)]
def ascent(t):return frenet(PULL,t)
cranecam=camera('02   La cripta   •   1883 — 1889',71,185,ascent,stop=8.147)
anim(cranecam.data.dof,'aperture_fstop',[(71,2.818),(81,4.113),(89,5.201),(107,7.147),(128,8.141)])
schedule=[
(71,1,-184.,30.317,6.775,'ffe3b7',.684,.343),
(83,1,-174.,33.46,6.243,'ffe2bf',.717,.377),
(90,1,-156.,36.775,6.202,'ffe9cd',.88,.395),
(99,1,-127,41.712,6.42,'ffecd5',1.128,.381),
(107,3,-111,41,2.809,'ffe9cb',5.71,.471),
(127,3,-140,21,5.279,'fed294',1.26,.346),
(136,2,-157,12,5.51,'ffbd73',1.52,.212),
(151,2,-109,27,5.983,'ffe4bc',1.61,.244),
(169,1,-68.4,28,5.86,'ffe8d1',1.126,.303),
(185,1,-27,27,6.251,'ffe6bf',1.394,.313)]
if 'abside' in args:
    from apse import *
    apse(True)
    from obrador_apse import cover
    cover(A2)
    from canals import marginal
    marginal('01 • Barcelona/05   Horts particulars')
    from brisa import breeze,silhouette
    breeze(sc,186,269);silhouette(sc)
    apse_view()
    schedule+=APSE_SUN
else:
    from canals import marginal
    marginal('01 • Barcelona/05   Horts particulars')
    from brisa import breeze,silhouette
    breeze(sc,117,185);silhouette(sc)
    from moll import travesses
    travesses(cl)
sunlight(schedule)
side_light()
atmosphere(haze=1.57,glow=.114)
from air import veil,horizon
veil(sc,1.429,(.533,.595,.676,1))
horizon(sc,(.533,.595,.676,1),.111)
from raw_air import clear_air
clear_air(sc)
sc.render.motion_blur_shutter=.202
anim(sc.render,'motion_blur_shutter',[(71,.178),(76,.095),(84,.075),(89,.074),(97,.094),(119,.167),(138,.205),(155,.2),(185,.207),(186,.136),(206,.158),(218,.139),(237,.161),(260,.223),(269,.249)])
sc.view_settings.exposure=-.216
sc.cycles.diffuse_bounces=2
sc.frame_start=71;sc.frame_end=269 if 'abside' in args else 185
sc.cycles.filter_width=1.071
finish('AbsisZ' if 'abside' in args else 'CriptaZD','71,84,101,121,149,174,185',99)

