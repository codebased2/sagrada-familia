import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from bell import *
campaniles(option('code','N'),0,'simple' in args)
g=Geo();g.box((0,0,-.6),(6100,6100,1.13),'Field');g.make('Plate','01')
camera('Close',1,525,lambda t:((92,-32,56),(33,0,56),11.9))
camera('Fachada',526,530,lambda t:((132,-28,26),(33,0,53),18.1))
camera('Cim',531,537,lambda t:((58,-27,97),(33,-11,90),24.03))
camera('Passió',538,705,lambda t:((-140,24,26),(-36,0,53),18.1))
basic_sky(1,-31,31,6,'ffefd9',1.06,.355)
atmosphere()
finish('Bell','526,532',526)
