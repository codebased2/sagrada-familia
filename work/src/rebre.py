"""Two camera check of a single placement with the surrounding structures removed."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from parvis import *
from stage import *
from llevant import landing
from pedres import llevant
from machina import torre
llevant()
landing(RIG,'05 • Naixement/04   Oficis')
sangla('N',0,RIG,False)
g=Geo()
g.cyl(33.5,-14.922,0,48.872,3.75,EARLY,32)
g.box((0,0,-.817),(300,300,.482),'Loam')
g.make('Study',RIG)
def shot(t):return torre(t*23/129)
cam=camera('Lli • repetició de la càmera',397,420,shot,stop=5.3)
# A camera at tower height, only for checking contact with the carriage lowered.
def close(t):
    h=prop(t,[(.0,50.869),(.206,51.063),(.456,51.21),(.52,51.073),(.613,50.72),(.715,50.246),(.82,50.236),(.97,50.434)])
    return ((40.646,-16.72,h+.416),(37.84,-15.69,h),63.4)
if 'detail' in args:
 sc.camera.data.lens=61
 for m in list(sc.timeline_markers):sc.timeline_markers.remove(m)
 cam=camera('Contacte',397,414,close,stop=6.71)
basic_sky(1,-41,31,5.718,'ffe7c0',1.05,.329)
sc.view_settings.exposure=-.193
sc.render.motion_blur_shutter=.073
sc.cycles.filter_width=1.046
sc.frame_start=397;sc.frame_end=418
finish('RebreAAD' if 'detail' in args else 'RebreAA','397,405,408,412',405)

