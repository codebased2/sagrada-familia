from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tetramorf import *
from calci import planes
from ponent import stone
from pedres import llevant
stone();llevant()
g=Geo();head(g,'K')
lion=g.make('Estudi de figura',HEADS)
planes(lion,'Leon')
study_parts(0.,'K')
for i,(a,e,F) in enumerate([(.038,4.09,88.),(1.218,2.814,76.),(-.192,-6.17,55.),(.477,3.311,58.),(-.074,-3.511,76.),(1.47,5.891,68.)]):
    p=(17.41*sin(a),-17.41*cos(a),e)
    q=(.0,-.173,3.999 if F>65. else 3.29)
    camera('Evangeli • %d'%i,1+i,1+i,lambda t:(p,q,F),stop=8)
sunlight([(1,1,28.,23.,6.217,'fff1dc',.881,.274),(2,0,-69.,31.,6.521,'ffedc9',.671,.253),(4,0,-31.,22.,6.694,'ffedd2',.741,.236),(6,1,-22.,13.,6.22,'ffedcc',.523,.267)])
atmosphere()
sc.frame_start=1;sc.frame_end=6;sc.render.use_motion_blur=False
sc.view_settings.exposure=-.313
finish(option('take','MarmolA'),'1,2,3,4,5,6',4)
