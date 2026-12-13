"""Tabletop tests for the suspended rig and apse fittings."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from palmes import *
from stage import *
if 'tot' in args:
    from orde import altar
    altar()
else:baldachin()
if 'talla' in args:
    from imatge import talla
    talla()
if 'pipes' in args:
    from canonada import organ
    organ()
g=Geo()
g.box((0,42,13),(160,2,45),mat('Fosc • prova de la pell','3a332d',.91))
g.box((0,7,-.15),(64,96,.316),'Basalt')
g.make('Recinte de prova',DOME)
lamp('Finestra alta','AREA',(-14.7,4.01,17.74),(0,15,11.),3776,'ffddaa',12.26)
lamp('Claror freda del matí','AREA',(14.2,4.25,24.17),(0,25,9.0),4937,'a5d4ff',9.786)
lamp('Contrallum','AREA',(.0,38.73,16.48),(0,27,7.0),1954,'ffad58',5.8)
atmosphere(interior=True,glow=.127)
sc.render.use_motion_blur=False
sc.cycles.max_bounces=4
sc.cycles.diffuse_bounces=2
sc.view_settings.exposure=.412
camera('La llum del dosser',1,2,lambda t: ((-1.451,-1.638,1.643),(.065,15.08,9.207),81.3),stop=7.17)
camera('Fris',3,4,lambda t: ((3.513,5.741,8.414),(1.104,13.7,10.17),119.),stop=6.78)
camera('Altar',5,6,lambda t: ((-2.314,-7.841,1.756),(.11,15.1,5.7),39.3),stop=5.74)
camera('Orgue',7,8,lambda t: ((.46,3.742,1.715),(.03,15.18,4.458),26.4),stop=8.)
sc.frame_start=1;sc.frame_end=8
finish(option('take','OratoriA'),'1,3,5,7',1)

