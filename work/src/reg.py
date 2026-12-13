import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from stage import *
from company import *
for i,(name,role) in enumerate([(VEST,'walk'),(VEST,'stoop'),(PULL,'tug'),(SAPPER,'chisel'),(WORK,'guide'),(WOMAN,'walk')]):
    player('Company',(i*1.43-3.7,0,0),-.81 if i!=3 else -.27,role,name,period=22,cap='473727' if name==VEST else None)
g=Geo();g.box((0,0,-.25),(500,500,.5),'Quarry floor');g.make('Lime','Works')
camera('Movement',1,33,lambda t:((.18,-9,1.28),(0,0,.84),34),stop=7)
basic_sky(1,-45,35,4.6,'fff2da',1.0,.31)
finish('Moves','2,9,14',10)

