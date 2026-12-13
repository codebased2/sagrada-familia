import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from registre import *
if 'inside' in args:
    r=Survey('interiors')
    r.make(slice(None),'2017    •    The nave','Reference',materials=r.looks(em=.48))
    basic_sky(1,-27,36,3,'ffecd9',1.59,.36)
    paths=[((0,-45,1.6),(0,-6,14),20),((0,-24,2.4),(0,-17,45),16),((1,-18,1.9),(-22,-23,15),23),((0,-16,6),(1,25,18),30)]
    sc.view_settings.exposure=.674
    nm='NavScan'
else:
    r=Survey('natal')
    r.make(slice(None),'2017    •    The Nativity','Reference',materials=r.looks(sat=.812,gain=float(option('gain','1')),weather=.174))
    basic_sky(1,-28,34,5.718,'ffe7c0',1.05,.329)
    paths=[((79.,-1.,14.),(38,0,17.),24),((58.,-11,7.32),(37,0,9.),34),((55.,-11,12),(37,-11.3,10.),35),((53.,-.5,6.),(39,0,7.),45),((48.,-8.4,15.),(37,11,10.),27)]
    sc.view_settings.exposure=-.193
    nm='NatScan'
for j,(p,q,l) in enumerate(paths):
    camera('View / %d'%j,j+1,j+1,lambda t:(p,q,l),stop=16)
finish(nm,'1,2,3,4',1)
