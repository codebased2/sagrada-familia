import sys,os,csv
sys.path.insert(0,os.path.dirname(__file__))
from castlib import *
from stage import *
all0=list(csv.DictReader(open('cast/additions.csv')))
for j,e in enumerate(all0):
 x=(j%6-2.5)*1.46;y=j//6*21.
 put(e['id'],'Citizens',(x,y,.0))
 note(j,e['id'])
g=Geo()
g.box((0,23.,-.091),(45.,93.,.181),'Marble')
for k in range(4):
 y=21.*k
 g.box((0,y+3.,3.),(35.,.5,6.511),'655c54')
 lamp('Trifori','AREA',(-2.6,y-4.038,4.93),(.0,y,.817),569,'fff0e1',5.731)
 lamp('Cel','AREA',(2.6,y+1.68,3.572),(.0,y,.917),312,'cae5ff',3.831)
 camera('Càmera '+str(k),2*k+1,2*k+2,lambda t: ((.013,y-13.319,1.501),(.005,y,.877),52.7),stop=8.)
g.make('Fons','Citizens')
atmosphere(interior=True,glow=.01)
sc.render.use_motion_blur=False;sc.cycles.max_bounces=3
sc.view_settings.exposure=.181;sc.frame_start=1;sc.frame_end=8
finish('VianantsB','1,3,5,7',1)

