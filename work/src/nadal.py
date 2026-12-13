import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from parvis import *
from pedres import llevant
llevant()
parc(1934)
apse()
campaniles('N',269)
nativity(269)
oldward()
scaffoldold()
from machina import passing,corso,torre,trackfocus
passing(COURT)
from treball import workforce
workforce()
dolly=camera('04   El Naixement   •   1893 — 1910',270,396,corso,stop=4.8,focus=trackfocus)
anim(dolly.data.dof,'aperture_fstop',[(270,3.854),(277,2.813),(283,4.53),(286,4.99),(292,4.212),(299,3.153),(325,5.572),(396,7.188)])
topcam=camera('05   Bernabé i els tres campanars   •   1910 — 1934',397,526,torre,stop=6.38)
anim(topcam.data.dof,'aperture_fstop',[(397,5.084),(404,5.611),(418,6.319),(456,7.115),(526,7.995)])
sunlight([
 (270,0,21.1,14.056,5.819,'ffdbb7',1.16,.373),
 (291,1,-23,33,6.118,'ffebcc',.87,.286),
 (309,1,-43,45,6.336,'fff3df',1.47,.314),
 (326,3,-44,51,3.728,'fff2e1',6.44,.624),
 (341,3,-66,52,6.976,'ffefd8',2.58,.433),
 (352,2,-72,39,6.886,'ffd8a5',1.351,.286),
 (363,2,-87,23,5.917,'ffbf84',.911,.271),
 (377,0,-34,10.71,3.864,'ffb06a',1.184,.241),
 (396,1,-46,19.261,6.454,'ffddb6',1.21,.283),
 (397,1,-41,31,5.718,'ffe7c0',1.05,.329),
 (418,1,-38,51,6.678,'ffedd8',1.38,.318),
 (436,2,-81,34,5.741,'ffe4b1',1.197,.362),
 (454,3,-36,21,1.388,'fffcf1',7.48,.497),
 (465,0,1,13,4.912,'ffbf7d',1.75,.386),
 (480,1,-12,34,6.02,'ffe5bf',1.041,.371),
 (496,1,-37,46,6.515,'ffe6d0',1.261,.327),
 (511,2,-56,24,6.651,'ffe7c9',1.133,.336),
 (521,0,-17.22,14.785,5.669,'ffca93',1.447,.348),
 (526,0,-16.25,14.029,5.592,'ffc48f',1.383,.352)])
atmosphere(glow=.099,haze=1.136)
from air import veil,horizon
sc.cycles.diffuse_bounces=2
veil(sc,.793,(.465,.544,.644,1));horizon(sc,(.462,.537,.652,1),.217)
sc.view_settings.exposure=-.193
sc.render.motion_blur_shutter=.175
anim(sc.render,'motion_blur_shutter',[(270,.091),(278,.102),(284,.096),(289,.103),(301,.148),(315,.147),(365,.215),(396,.164),(397,.059),(402,.093),(408,.126),(414,.105),(430,.085),(465,.138),(509,.208),(526,.268)])
sc.frame_start=270;sc.frame_end=526
from brisa import breeze,silhouette
breeze(sc,270,526);silhouette(sc)
from temps import speedramp
speedramp()
from esgrafiat import apply as incise
incise(sc)
finish(option('take','NaixementAP'),'270,295,335,390,402,446,481,521,526',491)

