"""One rise from the timber cart to the first four bell towers.
The man catching the stone stays at his station within the wide shot. A move
along the same radius follows the first pinnacle and the opening Eixample."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile,clear_cameras
import common
openfile(common.option('from','NaixementAQ'))
from stage import *
from machina import frenet
# Smooth extension of the cart's original move.
path=[
(340,83.93,-19.75,16.85,34.02,-.08,14.72,29.52),
(345,87.11,-16.57,18.01,33.941,.153,16.174,29.59),
(352,91.556,-11.616,19.069,33.72,.225,17.913,29.32),
(365,98.913,-2.218,20.84,33.42,.147,20.546,26.62),
(375,102.375,3.675,23.146,33.16,.099,22.989,24.896),
(385,103.281,6.938,26.395,32.943,.119,25.814,23.786),
(395,102.017,7.844,30.697,32.658,.219,28.941,23.106),
(402,99.649,7.011,34.217,32.541,-.095,31.963,23.193),
(412,94.714,3.172,39.292,32.696,-.853,36.709,24.103),
(421,89.319,-2.471,44.69,32.946,-2.173,41.934,25.767),
(428,85.033,-7.966,49.613,33.183,-3.747,46.521,27.019),
(436,80.047,-14.94,55.968,33.267,-5.702,52.663,28.368),
(442,76.462,-19.193,61.045,33.541,-7.037,58.501,29.763),
(451,72.268,-22.973,68.577,33.714,-8.618,66.987,32.088),
(459,71.183,-22.061,75.665,33.684,-9.043,74.943,33.768),
(465,72.595,-18.227,81.144,33.641,-8.83,80.729,34.456),
(475,81.25,-10.46,89.55,33.63,-7.41,88.69,34.02),
(480,87.42,-5.15,94.11,33.62,-5.92,90.66,32.91),
(485,94.37,1.46,96.60,33.49,-4.12,88.63,31.3),
(490,104.79,9.4,98.09,32.46,-2.6,82.07,29.32),
(495,118.51,16.93,100.35,30.25,-1.99,74.78,27.1),
(499,133.38,26.57,103.3,27.81,-1.3,68.3,25.8),
(505,161.22,46.6,109.31,23.46,.1,57.96,24.7),
(514,199.76,75.93,118.84,16.71,2.42,43.78,24.2),
(519,214.04,88.26,123.69,13.28,3.74,38.14,24.4),
(523,220.58,94.38,125.67,11.6,4.41,36.12,24.6),
(526,221.94,95.68,126.05,11.25,4.57,35.74,24.61)]
clear_cameras(340,526)
ca=camera('04–05  •  Del carro als campanars',340,526,lambda t:frenet(path,t),stop=5.91)
anim(ca.data.dof,'aperture_fstop',[(340,5.91),(386,6.81),(422,6.316),(460,6.974),(520,7.965)])
# Soften the solar jump that originally crossed an edit at the end of 1910.
for ob in [o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN']:
    for source in [ob,ob.data]:
        if not source.animation_data:continue
        for c in channels(source):
            for k in c.keyframe_points:
                t,y=k.co
                if abs(t-397.)<.01:k.co_ui=(400.5,y)
                if abs(t-396.)<.01:k.co_ui=(392.5,y)
            c.update()
sc.frame_start=270;sc.frame_end=526
finish(option('take','RoserR'),'270,301,335,340,372,387,396,401,415,428,437,448,456,467,483,495,509,526',386)
