import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from performance import *
from stage import *
g=Geo();g.box((0,0,-.099),(240,240,.197),'b7aa96');g.make('Ground','Test')
for i,action in enumerate(['lift','walk','hammer','sweep','look','signal','duck','sight']):
    line=i*35+11
    for j,who in enumerate(['c','g','v','c']):
        x=(j-1.5)*1.611;ang=[.471,-.126,-.193,-1.431][j]
        cap=['514439','92735e',None,'483633'][j]
        ob,a=play('Test',(x,0,0),ang,who+action,1.746,line-1,line+28,line,24,False,cap,costume=j)
        if action=='lift':pailbridge('Test',ob,a,line,24,line-1,line+28)
    camera(action,line,line+26,lambda t:((.0,-9.141,1.337),(.0,0,.914),50.063),stop=8)
basic_sky(1,-36,32,6.2,'ffe2ba',1.412,.347)
sc.render.use_motion_blur=False
finish('Rig','11,16,22,28,34,50,81',22)
