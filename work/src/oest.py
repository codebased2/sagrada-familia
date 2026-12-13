import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from passio import *
from ponent import stone
from pedres import llevant
from machina import frenet
llevant();stone()
parc(1977)
apse()
campaniles('N',576,True)
nativity(576,True)
campaniles('P',575)
passion(575)
from rasants import reinforced
from entramat import equips,taller
reinforced(RIBS)
equips(RIBS)
taller(RIBS)
from formigo import laboratori
laboratori(RIBS)
from treball import patina
patina()
WEST=[
(576,-193.141,-96.627,81.146,-54.359,-10.811,41.421,20.841),
(582,-165.516,-78.73,63.417,-49.183,-10.381,22.752,22.429),
(592,-104.518,-48.997,36.361,-39.835,-5.316,3.837,29.177),
(600,-73.661,-38.172,23.937,-36.617,-4.371,-.927,34.875),
(609,-63.811,-23.964,12.323,-37.576,-3.235,2.161,33.772),
(622,-58.213,-10.963,9.472,-40.936,-3.767,7.617,31.611),
(635,-65.823,8.493,15.356,-39.216,3.119,12.247,28.86),
(649,-78.632,26.786,20.567,-37.722,3.016,19.453,26.773),
(662,-85.183,39.171,32.403,-36.814,4.021,28.774,23.944),
(673,-90.761,50.552,50.961,-35.894,4.498,46.951,21.395),
(684,-114.316,66.173,77.552,-32.31,3.711,52.337,20.936),
(693,-157.236,79.371,99.857,-18.594,1.736,47.633,22.313),
(701,-207.974,94.383,123.437,-6.514,.824,38.268,23.776),
(703,-216.842,96.933,126.112,-5.174,.776,37.183,24.572)]
def west(t):return frenet(WEST,t)
camera('07   La Passió   •   1954 — 1977',576,703,west,stop=6.14)
sunlight([
 (576,0,-165.615,17.533,6.461,'ffc786',1.17,.298),
 (589,2,-137,27,6.346,'ffe5b4',1.266,.344),
 (598,1,-107,38,5.661,'ffedcf',1.345,.342),
 (608,3,-121,43,3.779,'ffe9c8',4.796,.447),
 (620,1,-149,36,6.681,'ffedd3',1.225,.268),
 (631,1,-166,21,6.303,'ffda9e',1.064,.295),
 (638,0,-167,14,4.69,'ffc07d',.859,.285),
 (650,3,-138,33,4.217,'fff5e1',5.711,.578),
 (663,1,-128,36,6.779,'ffedce',1.111,.268),
 (673,2,-151,24,6.216,'ffd29e',1.316,.302),
 (683,3,-118,42,3.271,'fff7ec',5.766,.523),
 (696,2,-121,26,6.189,'ffdcac',1.36,.291),
 (703,2,-142,20,5.915,'ffcc97',1.142,.281)])
atmosphere(glow=.107,haze=1.147)
from air import veil,horizon
from brisa import breeze,silhouette
breeze(sc,576,703);silhouette(sc)
sc.cycles.diffuse_bounces=2
veil(sc,.889,(.493,.588,.736,1))
horizon(sc,(.493,.588,.736,1),.213)
sc.view_settings.exposure=-.216
anim(sc.render,'motion_blur_shutter',[(576,.177),(602,.134),(622,.171),(659,.178),(681,.184),(694,.143),(703,.143)])
sc.frame_start=576;sc.frame_end=703
finish(option('take','PassioFS' if 'void' in args else 'PassioF'),'579,610,644,660,671,686,701',685)

